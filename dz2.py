class Computer:
    def __init__(self, cpu, ram):
        self.cpu = cpu
        self.ram = ram
        self.programs_running = []

    def run_program(self, program_name):
        if len(self.programs_running) < 3:
            self.programs_running.append(program_name)
            print(f"Запуск програми: {program_name}")
        else:
            print("Занадто багато програм відкрито.")

    def system_info(self):
        print(f"CPU: {self.cpu}, RAM: {self.ram}GB")
        print(f"Запущені програми: {self.programs_running}")


class Phone:
    def __init__(self, number):
        self.number = number

    def call(self, other_number):
        print(f"Дзвінок з {self.number} на {other_number}...")

    def receive_call(self, caller_number):
        print(f"Вхідний дзвінок від {caller_number}")


class SmartPhone(Computer, Phone):
    def __init__(self, cpu, ram, number, os):
        Computer.__init__(self, cpu, ram)
        Phone.__init__(self, number)
        self.os = os

    def device_info(self):
        print("Інформація про пристрій:")
        print(f"Номер телефону: {self.number}")
        print(f"Операційна система: {self.os}")
        self.system_info()
        print("--------------------------")


my_phone = SmartPhone(cpu="Snapdragon 8 Gen 1", ram=8, number="+380961112233", os="Android 13")

my_phone.device_info()


my_phone.call("+380501234567")
my_phone.receive_call("+380673334455")

my_phone.run_program("YouTube")
my_phone.run_program("Telegram")
my_phone.run_program("Instagram")
my_phone.run_program("Chrome")  # Перевірка обмеження
my_phone.device_info()