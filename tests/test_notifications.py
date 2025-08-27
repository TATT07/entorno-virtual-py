import pytest
from src.notifications import NotificationService, EmailNotification, SMSNotification

def test_email_notification(capsys):
    service = NotificationService(EmailNotification())
    service.notify("Bienvenido al sistema", "usuario@ejemplo.com")
    captured = capsys.readouterr()
    assert " Enviando email a usuario@ejemplo.com: Bienvenido al sistema" in captured.out

def test_sms_notification(capsys):
    service = NotificationService(SMSNotification())
    service.notify("Tienes un nuevo mensaje", "+573001112233")
    captured = capsys.readouterr()
    assert " Enviando SMS a +573001112233: Tienes un nuevo mensaje" in captured.out
