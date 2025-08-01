import requests  # HTTP 요청을 보낼 때 사용하는 라이브러리

# 1. 발급받은 채널 액세스 토큰을 입력합니다.
access_token = 'your_access_token_here'  # 실제 액세스 토큰으로 변경해야 합니다.

# 2. 메시지를 보낼 대상의 사용자 ID를 입력합니다. (이 ID는 여러분이 직접 수집하거나 웹훅을 통해 알 수 있습니다)
user_id = 'user_id_here'  # 실제 사용자 ID로 변경해야 합니다.

# 3. HTTP 요청 헤더를 설정합니다. 여기에는 액세스 토큰이 필요합니다.
headers = {
    'Content-Type': 'application/json',
    'Authorization': f'Bearer {access_token}'
}

#4. 메시지 내용을 설정합니다. 여기서는 간단한 텍스트 메시지를 보냅니다.
data = {
    "to": user_id,
    "messages": [
        {
            "type": "text",  # 텍스트 메시지 타입
            "text": "Hello from Python!"  # 실제로 보낼 메시지 내용
        }
    ]
}

# 5. POST 요청을 통해 LINE API로 메시지를 보냅니다.
response = requests.post(
    'https://api.line.me/v2/bot/message/push',  # 메시지 푸시 API 엔드포인트
    headers=headers,  # 앞서 설정한 헤더
    json=data  # 보내려는 데이터
)

# 6. 응답 확인
if response.status_code == 200:
    print("메시지가 성공적으로 전송되었습니다.")
else:
    print(f"메시지 전송 실패: {response.status_code}")

