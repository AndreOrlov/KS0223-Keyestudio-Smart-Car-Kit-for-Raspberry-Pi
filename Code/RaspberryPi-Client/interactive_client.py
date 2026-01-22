import socket
import sys

HOST = '192.168.1.100'  # Замените на IP Raspberry Pi
PORT = 5051

commands = {
    '1': 'DirForward',
    '2': 'DirBack',
    '3': 'DirLeft',
    '4': 'DirRight',
    '5': 'DirStop',
    'w': 'CamUp',
    's': 'CamDown',
    'a': 'CamLeft',
    'd': 'CamRight'
}

print("Подключение к Raspberry Pi...")
print("Команды:")
print("  1 - Вперед")
print("  2 - Назад")
print("  3 - Влево")
print("  4 - Вправо")
print("  5 - Стоп")
print("  w - Камера вверх")
print("  s - Камера вниз")
print("  a - Камера влево")
print("  d - Камера вправо")
print("  q - Выход")

try:
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect((HOST, PORT))
    print(f"Подключено к {HOST}:{PORT}")

    while True:
        cmd = input("\nВведите команду: ").strip().lower()

        if cmd == 'q':
            break

        if cmd in commands:
            client.send(commands[cmd].encode())
            print(f"Отправлено: {commands[cmd]}")
        else:
            print("Неизвестная команда")

    client.close()
except Exception as e:
    print(f"Ошибка: {e}")
