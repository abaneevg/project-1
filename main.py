words={
'КЕК':'Злорадство',
'КАЙФ':'Приятно',
'КРИНЖ': 'Что-то очень странное или стыдное',
'РОФЛ':'Шутка'
}
while True:
    word=input('Введите слово')
    if word in words.keys():
        print(words[word])
    else:
        print('Такого слова нет')
