'''
import _elementtree
from numpy.matlib import empty

def bigst_numlst_in_lst(lst):
    num_max = ""
    i = 0
    j = 0

    while i < len(lst):
        if len(lst[i]) > len(num_max):
            num_max = ""
            for j in range(j, len(lst[i])):
                num_max += "0"
        i += 1
    return num_max

def binary_or_strings(lst):
    fin_num = bigst_numlst_in_lst(lst)
    i = 0
    j = 0
    print(fin_num)
    while j < len(lst):
        while i < len(lst[j]):
            if lst[j][i] == "1":
                fin_num = fin_num.split(i) + "1" + fin_num.split(i + 1)
            i = i + 1
        j = j + 1
        i = 0

    return fin_num

print(bigst_numlst_in_lst(["10100101","00001","","10","1"]))

def tree_replace(tr1, tr2, val):
    for b in tr1.label:
        if b == val:
            b.new_tree(val, tr2.label)


    return tr1

def max_separated_sublist_sum(lst):
    if len(lst) == 0:
        return 0
    final_sum_lst = []
    new_lst = []

    for i in range(len(lst)):
        for k in range(2, len(lst) - i):
            sum = 0
            for j in range(i, len(lst), k):
                sum += lst[j]

            final_sum_lst.append(sum)

    max = 0
    for k in final_sum_lst:
        if k > max:
            max = k

    if max <= 0:
        return 0
    return max

def semi_perfect(n):
    lst = []

    for i in range(1, n):
        if n % i == 0:
            lst.append(i)

    def helper(n, lst):

        if n == 0:
            return True
        if n < 0 or not lst:
            return False

        return helper(n - lst[0], max([0] , lst[1:])) or helper(n, max([0], lst[1:]))

    return helper(n, lst)


class Subscriptions:

    def __init__(self, library):
        # library
        self.library = library

        # dic (id : name)
        self.users = {}

        # dic (user_id: books_id)
        self.user_books = {}

        # dic (book_id: user_id)
        self.book_users = {}


    def  add_user(self, user_id, name):
        if user_id in self.users:
            return False

        self.users[user_id] = name
        self.user_books[user_id] = []

        return True

    def user_checkout_book(self, user_id, book_id):
        if not self.library.checkout_book(book_id):
            return False

        if book_id in self.book_users and self.book_users[book_id] != []:
            return False

        if user_id in self.user_books:
            self.user_books[user_id].append(book_id)
        else:
            self.user_books[user_id] = [book_id]

        if book_id in self.book_users:
            self.book_users[book_id].append(user_id)
        else:
            self.user_books[book_id] = user_id

        return True


    def return_book(self, book_id):
        if book_id in self.book_users and self.library.return_book(book_id):
            self.user_books[self.book_users[book_id][0]].remove(book_id)
            del(self.book_users[book_id])

            return True

        return False

    def user_books(self, user_id):
        if user_id not in self.users:
            raise KeyError("user not in users")

        lst_books = []

        for book in self.user_books[user_id]:
            lst_books.append(book)

        return lst_books

def increasing_path(t):
    if t.is_leaf():
        yield t.label

    for b in t.branches:
        if b.label > t.label:
            yield from increasing_path(b)

def is_all_n_cond(n, cond):
    if n < 10:
        return cond(n)

    return cond(n % 10) and is_all_n_cond(n // 10, cond)

def max_prefix(n, cond):
    if n == 0:
        return 0

    if is_all_n_cond(n, cond):
        return n
    else:
        return max_prefix(n // 10, cond)


def lca(t, label1, label2):
    if t.label == label1 or t.label == label2:
        return t.label

    found_result = []

    for b in t.branches:
        res = lca(b, label1, label2)
        if res is not None:
            found_result.append(res)

    if len(found_result) >= 2:
        return t.label

    if len(found_result) == 1:
        return found_result[0]

    return None



'''

def helper(a,b):
    if a > b:
        return a + b * 10
    elif a < b:
        return b + a * 10
    else:
        return a

def smallest_interleave(a, b):
    fin_lst = []

    while a != 0 or b != 0:
        fin_lst.append(helper(a%10, b%10))

        a // 10
        b // 10

    fin_num = 0

    for num in range(len(fin_lst) - 1, 0, -1):
        fin_num += fin_lst[num] * (10 * (num + 1))


    return fin_num + fin_lst[0]


















