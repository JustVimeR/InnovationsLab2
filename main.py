import time
import random

class InnovationLifecycle:
    def __init__(self, name):
        self.name = name
        self.stages = [
            "Ідея", 
            "Наукове обґрунтування", 
            "Прототип (MVP)", 
            "Виробництво/Впровадження", 
            "Експлуатація", 
            "Трансформація"
        ]
        self.current_stage_idx = 0
        self.is_failed = False

    def process_stage(self):
        stage = self.stages[self.current_stage_idx]
        print(f"\n>>> ЕТАП: {stage}")
        
        # Симуляція ризиків на кожному етапі
        risk = random.random()
        time.sleep(1)
        
        if risk < 0.15: # 15% шанс невдачі на етапі
            print(f"!!! Критична помилка на етапі {stage}. Проект зупинено.")
            self.is_failed = True
        else:
            print(f"Успішно завершено: {self.get_stage_result(stage)}")
            self.current_stage_idx += 1

    def get_stage_result(self, stage):
        results = {
            "Ідея": "Сформовано концепцію Crypto-Fiat Gateway.",
            "Наукове обґрунтування": "Доведено математичну модель обміну.",
            "Прототип (MVP)": "Створено працюючий SDK на Python.",
            "Виробництво/Впровадження": "Отримано ліцензію, підключено перші 10 магазинів.",
            "Експлуатація": "Стабільний потік транзакцій, позитивний ROI.",
            "Трансформація": "Продукт успішно оновлено до версії 2.0 (Web3 Support)."
        }
        return results.get(stage, "Результат не визначено")

    def run_simulation(self):
        print(f"Запуск аналізу життєвого циклу інновації: {self.name}")
        print("-" * 50)
        while self.current_stage_idx < len(self.stages) and not self.is_failed:
            self.process_stage()
        
        if not self.is_failed:
            print("\n" + "="*50)
            print(f"ІННОВАЦІЯ '{self.name}' УСПІШНО ПРОЙШЛА ПОВНИЙ ЦИКЛ.")
            print("="*50)

# Запуск програми
if __name__ == "__main__":
    innovation = InnovationLifecycle("AnyPay Crypto-Gateway")
    innovation.run_simulation()