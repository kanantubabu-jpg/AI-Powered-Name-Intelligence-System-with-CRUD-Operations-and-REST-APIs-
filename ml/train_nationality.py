from services.nationality_service import get_nationality

if __name__ == '__main__':
    examples = ['maria', 'john', 'akiko', 'li', 'henry']
    for name in examples:
        print(f'{name} -> {get_nationality(name)}')
