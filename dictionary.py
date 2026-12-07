#1 method

stock_prices={
    'company':'xntrova',
    'prices':100
}
stock_prices['name']='raj'


print(stock_prices)




daily_task={
    "comany":'xntrova'
}
daily_task['price']=[1,2,3,4,5,6]

print(daily_task)

#update------

daily_task={
    "comany":'xntrova',
    "price":10
}
daily_task['price']=15

print(daily_task)

print(type(daily_task))

#delete--------------

daily_task={
    "comany":'xntrova',
    'price':10
}

print(daily_task)

del daily_task['price']

print(daily_task)




#return all values

stock={
    'company':'sdkdk',
    'prices':12
}
print(stock.items())


#values

stock={
    'company':'sdkdk',
    'prices':12
}
print(stock.items())

keys

stock={
    'company':'sdkdk',
    'prices':12
}

print(list((stock.values())))

#clear

stock={
    'company':'wioe',
    'prices':4
}
stock.clear()
print(stock) 



s = "hello world hello python world hello"

words = s.split()
freq = {}

for word in words:
    if word in freq:
        freq[word] += 1
    else:
        freq[word] = 1

print(freq)


# calulate words



str="this is the arya clg "
word=str.split()
freq={}

for i in word:
    if i in freq:
        freq[i]+=1
    else:
        freq[i]=1

print(freq)