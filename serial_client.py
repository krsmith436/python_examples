import serial
import time

bluetoothSerial = serial.Serial("/dev/rfcomm0", baudrate=9600)
time.sleep(1)

while True:
	command = input("Enter command:")
	if command == 'h':
		command = command + '\r'
		bluetoothSerial.write(command.encode('utf-8'))
		rx_data = bluetoothSerial.readline().strip().decode("utf-8")
		print(rx_data)
	else:
		print(f"Invaild command: {command}")
