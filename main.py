from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
import smtplib
import os
from dotenv import load_dotenv


def main():
    load_dotenv()
    email_from = os.environ["EMAIL_FROM"]
    email_from_password = os.environ["EMAIL_FROM_PASSWORD"]
    email_to = os.environ["EMAIL_TO"]
    msg = MIMEMultipart()
    msg["From"] = email_from
    msg["To"] = email_to
    msg["Subject"] = "Тестовое сообщение"
    completed_projects = ["Api Web-Сервисов", "Web Разработка (HTML/CSS)", "Git и GitHub", "Командная строка", "Основы Python(Devman)"]
    projects_in_progress = ["Введение JavaScript", "Продвинутая верстка Html/Css", "Основы Python(Buro20)"]
    time = "2 года 11 месяцев"
    if completed_projects:
        message_text = f"Привет Мама(Папа), я занимаюсь в школе третье место уже {time}. В процессе я выполнил модули: {completed_projects}! Сейчас я работаю над модулями {projects_in_progress}. Обучение мне нравится, я получил море знаний!"
    else:
        message_text = f"Привет Мама(Папа), я занимаюсь в школе третье место уже {time}. Сейчас я работаю над модулями {projects_in_progress}. Пока что я улучшаю свои навыки и узнаю много нового!"
    msg.attach(MIMEText(message_text, "plain"))
    server = smtplib.SMTP_SSL('smtp.gmail.com:465')
    server.login(email_from, email_from_password)
    server.sendmail(email_from, email_to, msg.as_string())
    server.quit()


if __name__ == '__main__':
    main()
