types = {
    1: 'Блокирующий',
    2: 'Критический',
    3: 'Значительный',
    4: 'Незначительный',
    5: 'Тривиальный'
}

tickets = {
    1: ['API_45', 'API_76', 'E2E_4'],
    2: ['UI_19', 'API_65', 'API_76', 'E2E_45'],
    3: ['E2E_45', 'API_45', 'E2E_2'],
    4: ['E2E_9', 'API_76'],
    5: ['E2E_2', 'API_61']
}

def remove_duplicates(dict):
    already_added = []
    without_duplicate = {}

    for key in dict:
        without_duplicate[key] = []
        for elem in dict[key]:
            if elem not in already_added:
                without_duplicate[key].append(elem)
                already_added.append(elem)
    return without_duplicate

def merge_types_tickets(types, tickets):
    result = {}
    for key in types:
        result[types[key]] = tickets[key]
    return result

print(merge_types_tickets(types, remove_duplicates(tickets)))