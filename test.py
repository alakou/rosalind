# from typing import Callable


# def nb(n):
#     def decorateur_test(fn: Callable) -> Callable:
#         def wrapper(*args, **kargs):
#             print(f"[LOG_START] IAM STARTING")
#             print(f"FUNC NAME:  {fn.__name__}")
#             for i, v in enumerate(args, start=1):
#                 print(f"ARG_{i} = {v}")
#             res = fn(*args, **kargs)
#             print(f"[LOG_END] IAM ENDING")
#             return [res, type(res)]
#         return wrapper
#     return decorateur_test

# @nb(3)
# def test(a: int, b: int):
#     return a+b


# print(test(5, 6))

numerateur = int(input (' Veuillez entrer le numerateur: '  ) )
denominateur = int(input(' Veuillez entrer le denominateur: ' ))
quotient = numerateur // denominateur 
reste = (numerateur % denominateur) / denominateur
#print ( numerateur, denominateur, quotient,  reste) 
print(f'Le resultat est de la division = {quotient + reste} ')