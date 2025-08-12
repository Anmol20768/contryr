country={'nep': 457 , 'usa': 460 , 'india':257, 'k':135}

print(country.get('nep' , 'not found'))
print(country.get('loas' , 'not found'))
print(list(country.items()))
print(list(country.values()))
print(country.popitem())
(country.clear())
print(country)