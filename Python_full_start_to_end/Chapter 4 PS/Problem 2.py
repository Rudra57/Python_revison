letter = '''Dear <|Name|>, 
You are selected! 
<|Date|> '''

print(letter.replace("<|Name|>", "Harry"))
print(letter.replace("<|Date|>", "05-26-2002"))