mycars = {
    'namecar':'ford',
    'status' : True,
    'price':200
    },{
    'namecar' : "lamborgini",
    'status' : False,
    'price' : 300
    },{
    'namecar' : 'ferrari',
    'status' : True,
    'price' : 150
    },{
        'namecar' : 'peraid',
        'status' : False,
        'price' : 20
    }
############################
def app ():
    info = input('az beyn 1 , 2 ,3 va 4 : ')
    if info == '1':
        print('car model : \n' , mycars[0]['namecar'])
        if mycars[0]['status'] == True :
            while True :
                print('shoma mitonid ejare ash konid baraye tayyd adad 1 ro vared kon va baray rad kardan 0', ' gheymat' , mycars[0]['price'])
                num = input('please enter number : ') 
                if num == '1':
                    print('shoma ba moafaghiat ejare kardid')
                    mycars[0]['status'] = False
                    break
                elif num == '0':
                    print('shoam ejare ra laghv kardid')
                    break
                else :
                    print('lotfan adad ra dorost vared konid!')
        else :
            print('in machine mojod nist !')
            ######################################################
    elif info == '2':
        print('car model : \n' , mycars[1]['namecar'])
        if mycars[1]['status'] == True :
            while True :
                print('shoma mitonid ejare ash konid baraye tayyd adad 1 ro vared kon va baray rad kardan 0' , 'gheymat' , mycars[1]['price'])
                num1 = input('please enter number : ') 
                if num1 == '1':
                    print('shoma ba moafaghiat ejare kardid')
                    mycars[1]['status'] = False
                    break
                elif num1 == '0':
                    print('shoam ejare ra laghv kardid')
                    break
                else :
                    print('lotfan adad ra dorost vared konid!')
                
        else :
            print('in machine mojod nist !') 
            ##############################################################    
    elif info == '3':
        print('car model : \n' , mycars[2]['namecar'])
        if mycars[2]['status'] == True :
            while True :
                print('shoma mitonid ejare ash konid baraye tayyd adad 1 ro vared kon va baray rad kardan 0' , 'gheymat ' , mycars[2]['price'])
                num2 = input('please enter number : ') 
                if num2 == '1':
                    print('shoma ba moafaghiat ejare kardid')
                    mycars[2]['status'] = False
                    break
                elif num2 == '0':
                    print('shoam ejare ra laghv kardid')
                    break
                else :
                    print('lotfan adad ra dorost vared konid!')
        else :
            print('in machine mojod nist !')
    elif info == '4':
        print('car model : \n' , mycars[3]['namecar'])
        if mycars[3]['status'] == True :
            while True :
                print('shoma mitonid ejare ash konid baraye tayyd adad 1 ro vared kon va baray rad kardan 0' , ' gheymat' , mycars[3]['price'])
                num3 = input('please enter number : ') 
                if num3 == '1':
                    print('shoma ba moafaghiat ejare kardid')
                    mycars[3]['status'] = False
                    break
                elif num3 == '0':
                    print('shoam ejare ra laghv kardid')
                    break
                else :
                    print('lotfan adad ra dorost vared konid!')
        else :
            print('in machine mojod nist !')  
    else : 
        print('adad dorost vared konid')        
while mycars[0]['status'] == True or mycars[1]['status'] == True or mycars[2]['status'] == True or mycars[3]['status'] == True :
    app()
