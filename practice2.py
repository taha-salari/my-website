class cars :
    def __init__(self):
        self.mojodi = 30000

        self.car = {
            'model': 'ferrari',
            'price' : 10000,
            'status' : True

        },{
            'model': 'ford GT',
            'price' : 20000,
            'status' : True
           
        },{
            'model': 'lamborghini',
            'price' : 2000,
            'status' : True

        },{
            'model': 'peride',
            'price' : 100,
            'status' : False

        }
        self.myCars = []
    def select(self):
        print('mojodi' , self.mojodi)
        print('please enter number cars :  1 , 2 , 3 , 4 , ||  5 : show your money || 6 : show your cars || 7 : sell your cars')
        self.num = input()
        if self.num == '1':
            print(f'model : {self.car[0]['model']} \n price : {self.car[0]['price']} \n status : {self.car[0]['status']}')
            if self.car[0]['status'] == False : 
                print('you can not buy it')
                print('\n ******************************************** \n')
            else :
                while 1 :
                    print('really if you want this enter y if you do not want this enter n :')
                    self.correct = input()
                    if self.correct == 'y' or self.correct == 'yes': 
                        if self.mojodi >= self.car[0]['price'] :                   
                            print('happy here you are sir/miss 🎉')
                            self.car[0]['status'] = False
                            self.mojodi = self.mojodi - self.car[0]['price']
                            self.myCars.append(self.car[0]['model'])
                            print('\n ******************************************** \n')
                            break
                        else : 
                            print('you can not buy it you don not have money')
                    elif self.correct == 'n' or self.correct == 'no' :
                        print('ok ! we back')
                        print('\n ******************************************** \n')
                        break
                    else : 
                        print('please enter the y or n this is incorrect')
                        print('\n ******************************************** \n')             
        elif self.num == '2':
            print(f'model : {self.car[1]['model']} \n price : {self.car[1]['price']} \n status : {self.car[1]['status']}')
            if self.car[1]['status'] == False : 
                print('you can not buy it')
                print('\n ******************************************** \n')
            else :
                while 1 :
                    print('really if you want this enter y if you do not want this enter n :')
                    self.correct = input()
                    if self.correct == 'y' or self.correct == 'yes':
                        if self.mojodi >= self.car[1]['price'] :                   
                            self.mojodi = self.mojodi - self.car[1]['price']
                            print('happy here you are sir/miss 🎉')
                            self.car[1]['status'] = False
                            self.myCars.append(self.car[1]['model'])
                            print('\n ******************************************** \n')
                            break
                        else : 
                            print('you can not buy it ! you don not have money ')
                            break
                    elif self.correct == 'n' or self.correct == 'no' :
                        print('ok ! we back')
                        print('\n ******************************************** \n')
                        break
                    else : 
                        print('please enter the y or n this is incorrect')
                        print('\n ******************************************** \n')
        elif self.num == '3':
            print(f'model : {self.car[2]['model']} \n price : {self.car[2]['price']} \n status : {self.car[2]['status']}')
            if self.car[2]['status'] == False : 
                print('you can not buy it')
                print('\n ******************************************** \n')
            else :
                while 1 :
                    print('really if you want this enter y if you do not want this enter n :')
                    self.correct = input()
                    if self.correct == 'y' or self.correct == 'yes': 
                        if self.mojodi >= self.car[2]['price'] :                   
                            self.mojodi = self.mojodi - self.car[2]['price']
                            print('happy here you are sir/miss 🎉')
                            self.car[2]['status'] = False
                            self.myCars.append(self.car[2]['model'])
                            print('\n ******************************************** \n')
                            break
                        else :
                            print('you con not buy it ! you don not have money')
                            print('\n ******************************************** \n')
                            break
                        
                    elif self.correct == 'n' or self.correct == 'no' :
                        print('ok ! we back')
                        print('\n ******************************************** \n')
                        break
                    else : 
                        print('please enter the y or n this is incorrect')
                        print('\n ******************************************** \n')
        elif self.num == '4':
            print(f'model : {self.car[3]['model']} \n price : {self.car[3]['price']} \n status : {self.car[3]['status']}')
            if self.car[3]['status'] == False : 
                print('you can not buy it')
            else :
                while 1 :
                    print('really if you want this enter y if you do not want this enter n :')
                    self.correct = input()
                    if self.correct == 'y' or self.correct == 'yes':                    
                        if self.mojodi >= self.car[3]['price'] :                   
                            self.mojodi = self.mojodi - self.car[3]['price']
                            print('happy here you are sir/miss 🎉')
                            self.car[3]['status'] = False
                            self.myCars.append(self.car[3]['model'])
                            print('\n ******************************************** \n')
                            break
                        else :
                            print('you can not buy it ! you don not have money')
                            print('\n ******************************************** \n')
                            break
                            
                    elif self.correct == 'n' or self.correct == 'no' :
                        print('ok ! we back')
                        break
                    else : 
        
                      print('please enter the y or n this is incorrect')
                      print('\n ******************************************** \n')
        elif self.num == '5' :
            print(f'mojodi : {self.mojodi}')
            print('\n ******************************************** \n')
        elif self.num == '6' :
            print(f'your cars : {self.myCars}')
            print('\n ******************************************** \n')
        elif self.num == '7':
            if len(self.myCars) == 0:
                print('you do not have any car stil !')
            else:
                while True:
                    print(f'your cars : {self.myCars}')
                    print(f'which one do you want sell ? 1 | 2 | 3 | 0 : exit')
                    self.getSell = int(input(''))

                    if self.getSell == 0:
                        print('you back')
                        break

                    for self.i in range(len(self.myCars)):
                        if self.getSell - 1 == self.i:
                            while True:
                                print(f'do you want sell {self.myCars[self.i]} ? if yes : y or no : n')
                                self.yn = input('')

                                if self.yn.lower() in ['y', 'yes']:
                                    print('you are sell your car')

                                    for self.j in range(len(self.car)):
                                        if self.car[self.j]['model'] == self.myCars[self.i]:
                                            self.car[self.j]['status'] = True
                                            self.mojodi = self.mojodi + self.car[self.j]['price']
                                            break

                                    self.myCars.pop(self.i)

                                    print(f'your cars : {self.myCars}')
                                    print(f'your salary : {self.mojodi}')
                                    print('\n ******************************************** \n')
                                    break

                                elif self.yn.lower() in ['n', 'no']:
                                    print('you are not sell your car')
                                    print('\n ******************************************** \n')
                                    break

                                else:
                                    print(f'you enter : {self.yn}')
                                    print('\n ******************************************** \n')

                            break

                    else:
                        print('you do not have this car !')

                    if len(self.myCars) == 0:
                        print('you do not have any car anymore!')
                        break
                    

            
        else:
            print('you enter incorrect')
            print('\n ******************************************** \n')

car = cars()
while car.car[0]['status'] == True or car.car[1]['status'] == True or car.car[2]['status'] == True or car.car[3]['status'] == True:
    car.select()