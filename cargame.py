command = ""
while True:
    command = input("> ").lower().strip()
    if command == "start":
        print("car is started......")
    elif command == 'stop':
        print("car is stopped......")
    elif command == 'help':
        print(''' 
      Start - to start the car.
      Stop - to stop the car 
      quit - exit''')
    elif command == 'quit':
        break
    else:
        print("Idont understand!!!!")