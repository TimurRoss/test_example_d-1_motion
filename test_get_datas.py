from motion.core import SmartCamera, RobotControl, LedLamp
import os
import time

smart_camera = SmartCamera("192.168.2.110")
robot = RobotControl("192.168.2.100") # подключение к роботу
lamp = LedLamp("192.168.2.101") # подключение к лампе

lamp.setLamp("0001") # красный свет

try:
    if robot.connect():
        lamp.setLamp("1000") # синий свет
        if robot.engage(): # проверка на включение моторов
            while 1:
                os.system('clear')
                print(f"Tool: {robot.getToolPosition()}") # Положение рабочего инструмента робота (полезно для addMoveToPointL)
                print(f"Joint (rad): {robot.getMotorPositionRadians()}") # Положение звеньев робота (полезно для addMoveToPointJ)
                print(f"State Out: {robot.getActualStateOut()}") # Состояние программы
                print(f"Robot State: {robot.getRobotState()}") # Состояние робота
                print(f"Robot Mode: {robot.getRobotMode()}") # Состояние режима работы робота
                print(f"LinearTrack: {robot.getLinearTrackPosition()}") # Положение линейного трека
                print(f"Tool State: {robot.getToolState()}") # Состояние рабочего инструмента
                print(f"Tick: {robot.getMotorPositionTick()}") # Положение звеньев робота в тиках
                print(f"Manipulability: {robot.getManipulability()}") # Степень способености манипулировать объектами или выполнять движения
                print(f"Temperature: {robot.getActualTemperature()}") # Температура моторов
                print(f"Detect people: {smart_camera.getPerson()}")
                time.sleep(0.01)
finally:
    robot.disengage() # завершение работы с роботом
