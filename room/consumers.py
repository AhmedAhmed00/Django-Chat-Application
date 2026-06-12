import json

from asgiref.sync import sync_to_async
from channels.generic.websocket import AsyncWebsocketConsumer

from .models import Message, Room


class ChatConsumer(AsyncWebsocketConsumer):
    async def connect(self) -> None:
        # خزن اسم الروت اللي المستخدم داخلها 
        self.room_name = self.scope['url_route']['kwargs']['room_name']
        # اعملي جروب للغرفة دي بالاسم دا بحيث ان اي مستخدم داخل الغرفة يستقبل نفس الرسايل 
        self.room_group_name = 'chat_%s' % self.room_name


        # الشانل نيم جانغو بيولدها لكل كونكشن يعني لكل اتصال يوزر بالسوكيت

        await self.channel_layer.group_add(
            self.room_group_name,
            self.channel_name,
        )
        await self.accept()

    async def disconnect(self, code: int) -> None:
        await self.channel_layer.group_discard(
            self.room_group_name,
            self.channel_name,
        )

    async def receive(self, text_data: str) -> None:
        data = json.loads(text_data)
        message = data['message'].strip()
        if not message:
            return

        user = self.scope['user']
        username = user.username if user.is_authenticated else 'Anonymous'
        db_user = user if user.is_authenticated else None

        await self.save_message(message, db_user)

        await self.channel_layer.group_send(
            self.room_group_name,
            {
                'type': 'chat_message',
                'message': message,
                'username': username,
            },
        )

    async def chat_message(self, event: dict) -> None:
        await self.send(text_data=json.dumps({
            'message': event['message'],
            'username': event['username'],
        }))

    @sync_to_async
    def save_message(self, body: str, user) -> Message:
        room = Room.objects.get(slug=self.room_name)
        return Message.objects.create(room=room, user=user, body=body) 