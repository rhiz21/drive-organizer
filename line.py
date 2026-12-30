import requests

# ------------------------------------------------------------------
# CLASS
# ------------------------------------------------------------------
class ResponseError(Exception):
    def __init__(self, msg, code):
        super().__init__(msg)
        self.code = code

class QuickReplyAction:
    def __init__(self, label, text, reply_type='message', image_url=''):
        self.label = label
        self.text = text
        self.type = reply_type
        self.image_url = image_url
    
    def get_json(self):
        return {
            'type': 'action',
            'imageUrl': self.image_url,
            'action': {
                'type': self.type,
                'label': self.label,
                'text': self.text
            }
        }

class Controller:
    def __init__(self, base_url, access_token):
        if not base_url or not access_token:
            raise ValueError("base_url and access_token must be provided.")

        self.base_url = base_url
        self.access_token = access_token
        self.headers = {
            'Content-Type': 'application/json',
            'Authorization': f'Bearer {self.access_token}'
        }

    def _push_core(self, data: dict):
        url = f'{self.base_url}/push'
        response = requests.post(
            url, 
            headers=self.headers, 
            json=data
        )
        response.raise_for_status() 

    def _reply_core(self, data: dict):
        url = f'{self.base_url}/reply'
        response = requests.post(
            url, 
            headers=self.headers, 
            json=data
        )
        response.raise_for_status()

    def push_text(self, user_id: str, text: str):
        data = {
            'to': user_id,
            'messages': [{
                'type': 'text',
                'text': text
            }]
        }
        self._push_core(data)

    def push_texts(self, user_id: str, texts: list[str]):
        messages = [{'type': 'text', 'text': text} for text in texts]
        data = {
            'to': user_id,
            'messages': messages
        }
        self._push_core(data)

    def push_text_quick_reply(self, user_id: str, text: str, qr_actions: list[QuickReplyAction]):
        items = [action.get_json() for action in qr_actions]
        data = {
            'to': user_id,
            'messages': [{
                'type': 'text',
                'text': text,
                'quickReply': {
                    'items': items
                }
            }]
        }
        self._push_core(data)

    def reply_text(self, reply_token: str, text: str):
        data = {
            'replyToken': reply_token,
            'messages': [{
                'type': 'text',
                'text': text
            }]
        }
        self._reply_core(data)

    def reply_text_quick_reply(self, reply_token: str, text: str, qr_actions: list[QuickReplyAction]):
        items = [action.get_json() for action in qr_actions]
        data = {
            'replyToken': reply_token,
            'messages': [{
                'type': 'text',
                'text': text,
                'quickReply': {
                    'items': items
                }
            }]
        }
        self._reply_core(data)

# ------------------------------------------------------------------
# MAIN
# ------------------------------------------------------------------
if __name__ == '__main__':
    pass