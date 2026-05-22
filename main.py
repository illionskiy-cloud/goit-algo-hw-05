import timeit

from boyer_moore_search import boyer_moore_search
from kmp_search import kmp_search
from rabin_karp_search import rabin_karp_search

def compare_algorithms(file, pattern):
    with open(file, 'r', encoding='utf-8') as f:
        text = f.read()
        times = {}
        times['Boyer-Moore'] = timeit.timeit(lambda: boyer_moore_search(text, pattern), number=100)
        times['KMP'] = timeit.timeit(lambda: kmp_search(text, pattern), number=100)
        times['Rabin-Karp'] = timeit.timeit(lambda: rabin_karp_search(text, pattern), number=100)
        for key, value in times.items():
            print(f'{key}: {value:.6f} секунд')

if __name__ == '__main__':
    print('Для статті 1 існуючого підрядка')
    compare_algorithms('стаття 1.txt', 'Експоненціальний пошук')
    print('\nДля статті 1 вигаданого підрядка')
    compare_algorithms('стаття 1.txt', 'Думи мої, думи мої, Лихо мені з вами')
    
    print('\nДля статті 2 існуючого підрядка')
    compare_algorithms('стаття 2.txt', 'Бінарні діаграми рішень (BDD)')
    print('\nДля статті 2 вигаданого підрядка')
    compare_algorithms('стаття 2.txt', 'Думи мої, думи мої, Лихо мені з вами')
