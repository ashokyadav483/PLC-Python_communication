########## PLC PYthon Communication ############### 
######## 1. OPC UA (Most Used in SCADA / Industry 4.0)
# from opcua import Client

# url = "opc.tcp://192.168.0.2:4840"
# client = Client(url)

# try:
#     client.connect()
#     print("Connected to PLC")

#     # Example Node
#     node = client.get_node("ns=4;i=2")

#     # Read
#     value = node.get_value()
#     print("Value:", value)

#     # Write
#     node.set_value(25)

# finally:
#     client.disconnect()

########🔌 2. Snap7 (Direct Siemens Communication)##########
# import snap7
# from snap7.util import get_int, set_int

# plc = snap7.client.Client()
# plc.connect("192.168.0.2", 0, 1)
# print(f"PLC Connected successful")

# # Read DB1.DBW0
# data = plc.read_area(snap7.type.Areas.DB, 1, 0, 2)
# value = get_int(data, 0)
# print("Read Value:", value)

# # Write value
# set_int(data, 0, 123)
# plc.write_area(snap7.type.Areas.DB, 1, 0, data)

# plc.disconnect()

#####🌐 3. Modbus TCP (Very Common in Industry)for Multi-vendor devices,PLC + VFD + Energy meters, Energy monitoring system, SCADA intergration,third-party devices
##pip install pymodbus pyserial for pymodbus
# from pymodbus.client import ModbusTcpClient

# client = ModbusTcpClient("192.168.0.2", port=502)
# client.connect()

# # Read Holding Register
# result = client.read_holding_registers(address=0, count=2, slave=1)

# if not result.isError():
#     print("Value:", result.registers)

# # Write
# client.write_register(0, 100, slave=1)

# client.close()

########🔌 4. Modbus RTU (RS232 / RS485)##### serial devices,old machies,RS232/R435 communication,Legacy sytem
# from pymodbus.client import ModbusSerialClient

# client = ModbusSerialClient(
#     method='rtu',
#     port='COM3',
#     baudrate=9600,
#     parity='N',
#     stopbits=1
# )

# client.connect()

# result = client.read_holding_registers(0, 1, slave=1)

# if not result.isError():
#     print("Value:", result.registers[0])
# client.close()

##########📡 5. MQTT (IIoT / Cloud Integration) Cloud Dashboard, Iot system, Cloud SCADA, Remote monitoring,Industry 4.O
#####
# import paho.mqtt.client as mqtt

# broker = "192.168.0.100"

# client = mqtt.Client()
# client.connect(broker, 1883)

# # Publish
# client.publish("plc/data", "100")

# # Subscribe
# def on_message(client, userdata, msg):
#     print("Received:", msg.payload.decode())

# client.subscribe("plc/data")
# client.on_message = on_message

# client.loop_forever()

# ############🗄️ 6. HTTP / REST API (Modern PLCs)For Web-based PLcs, APIs,IT-OT integration
# import requests

# url = "http://192.168.0.2/api/data"

# response = requests.get(url)

# print(response.json())

########📊 7. Serial (Custom Freeport – Advanced)For Custom device,Barcode scanners,Custom protocols, Sensors/scanners

# import serial

# ser = serial.Serial('COM3', 9600)

# ser.write(b'Hello PLC')

# data = ser.readline()
# print(data)

# ser.close()







