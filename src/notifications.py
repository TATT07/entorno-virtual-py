from abc import ABC, abstractmethod

class NotificationSender(ABC):
    """Interfaz para enviar notificaciones (DIP)."""
    @abstractmethod
    def send(self, message: str, recipient: str) -> None:
        pass


class EmailNotification(NotificationSender):
    """SRP: Clase que solo maneja emails."""
    def send(self, message: str, recipient: str) -> None:
        print(f" Enviando email a {recipient}: {message}")


class SMSNotification(NotificationSender):
    """SRP: Clase que solo maneja SMS."""
    def send(self, message: str, recipient: str) -> None:
        print(f" Enviando SMS a {recipient}: {message}")


class NotificationService:
    """Usa el principio DIP: depende de la abstracción, no de una clase concreta."""
    def __init__(self, sender: NotificationSender):
        self.sender = sender

    def notify(self, message: str, recipient: str) -> None:
        self.sender.send(message, recipient)
