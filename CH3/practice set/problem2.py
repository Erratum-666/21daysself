letter = ''' Dear <|Name|>,
You are selected!
<|Date|> '''

print(letter.replace("<|Name|>","Error").replace("<|Date|>","24 feb"))