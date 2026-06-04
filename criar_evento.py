from datetime import datetime, timedelta
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

SCOPES = ["https://www.googleapis.com/auth/calendar"]

# Carrega as credenciais
creds = Credentials.from_authorized_user_file(
    "token.json",
    SCOPES
)

# Conecta ao Google Calendar
service = build("calendar", "v3", credentials=creds)

# Data de amanhã
amanha = datetime.now() + timedelta(days=1)

# Evento das 19h às 23h
inicio = amanha.replace(hour=19, minute=0, second=0, microsecond=0)
fim = amanha.replace(hour=23, minute=0, second=0, microsecond=0)

evento = {
    "summary": "🎂 Festa de Aniversário",
    "location": "Minha Casa",
    "description": "Comemoração de aniversário com amigos e família.",
    "start": {
        "dateTime": inicio.isoformat(),
        "timeZone": "America/Sao_Paulo",
    },
    "end": {
        "dateTime": fim.isoformat(),
        "timeZone": "America/Sao_Paulo",
    },
}

evento_criado = service.events().insert(
    calendarId="primary",
    body=evento
).execute()

print("Evento criado com sucesso!")
print("Link:", evento_criado.get("htmlLink"))