
letter = '''
Dear <{Name}>,
You are selected!
<{Date}>
'''
print(letter.replace("<{Name}>", "moin").replace("<{Date}>", "12/12/2023"))