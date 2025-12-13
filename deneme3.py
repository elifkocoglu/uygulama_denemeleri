from abc import ABC, abstractmethod

class Gonder(ABC):
    @abstractmethod
    def send(self, message: str, recipient: str):
        pass

class EmailGonder(Gonder):
    def send(self, message: str, recipient: str):
        print(f"📧 E-POSTA gönderildi: {recipient} -> '{message[:30]}...'")

class SmsGonder(Gonder):
    def send(self, message: str, recipient: str):
        print(f"Sms gönderildi: {recipient} -> '{message[:30]}...'")

class Bildirim:
    def __init__(self, gonder: Gonder):
        self._gonder = gonder

    def notify(self, message: str, recipient: str):
 
        self._gonder.send(message, recipient)


email_service = Bildirim(EmailGonder())
email_service.notify("e-mail bildirimi", "elif@gmail.com")

print("-" * 15)

sms_service = Bildirim(SmsGonder())
sms_service.notify("sms bildirimi", "B013")