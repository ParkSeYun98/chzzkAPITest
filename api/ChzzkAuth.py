from urllib.parse import quote

class ChzzkAuth:
    def __init__(self, client_id, client_secret):
        self.client.id = client_id
        self.client.secret = client_secret
        self.naver_auth_url = "https://chzzk.naver.com/account-interlock"
        self.naver_token_url = "https://openapi.chzzk.naver.com/auth/v1/token"

    def get_auth_url(self, redirect_uri, state):
        """네이버 인증 코드를 받기 위한 URL을 생성합니다"""
        encoded_redirect = quote(redirect_uri)

        auth_url = (
            f" {self.naver_auth_url}"
            f" ?response_type=code"
            f" &clientId={self.client_id}"
            f" &redirectUri={encoded_redirect}"
            f" &state={state}"
        )

        return auth_url
