# 1. Functional programming

It is a coding paradigm where you treat computation as the evaulution of mathematical function, avoiding changing state and mutable data.

1. Pure funcation: it is a function that satisfies two conditions.
   1. Determinism: it always returns the exact same output for the exact same input.
   2. No Side Effects: It does not modify any external data, global variables, or input argument.
2. First-Class and Higer-Order Functions: In Python, functions are the first class citizen  
    1.
        ```python
        def greet(name):
            return f"Hello, {name}"

        # passing a function as an argument(Higer-Order Fucntion)
        def formal_greeting(func, user_name):
            return func(user_name).upper()
    
        print(formal_greting(greet,"Allice")
        ```

## 2. Lamba funciton

It is a small, anonymous funtion that is defined without a name and restricted to a single expression. It is primary used as "syntactic sugar" for short, one-off operation where defining a full funciton using def would be necessary overhead.
    1. lamba keyword: signals the creating of an inline funciton.
    2. arguments: A comma-separated list of input(can be zero or more).
    3. expression: A single line of code evaluated and implicity return(no return keyword is used).  

```python
# A lambda fucntion that adds two numbers
add = lambda x, y: x+y
print(add(5,3)) #output: 8
```

## Uses of lambda funciton

- Use with higher-order function: such as map, filter, sorted, this funciton required some prior processing on the data for input than the actual task

1. e.g map function is use to map the list of values into a single value and for maping it might need to apply or perform certain conditions on the data.

- example

  ```python
  numbers = [4,5,3]
  #square every number in the list
  sq_numbers = list(map(lambda x: x ** 2), numbers)print(sq_numbers)
  print(sq_numbers)
  ```

1. with filter function: filter function is used to extrac the elements from a sequence satisfying specific condition, lambda function can be used to specify the condition

- example

    ```python
    numbers = [1,2,3,4,5,6]
    # filter out odd numbers, leaving only even nuone
    even_numbers = list(filter(lambda x: x%2==0), numbers)print(even_numbers)
    ```

1. with sorted function: lambda function can be used with the sorted function to do the custome sorting

- eg.1

  ```python
  fruites = [banana, apple, papaya]
  sorted_words = sorted(words, key=lambda w : len(w))
  ```

- eg.2

  ```python
  pairs = [(1,'one'),(2,'two'),(3,'three'),(4,'four')]
  pairs.sort(key=lambda pair:pair[1])
  print(pairs) ouput: lre
  ```

  in data analysis using pandas library  
  in data analysis we normally work on large amout of data therefore to convert the given data into another form apply function of pandas library

1. with inline condition  

   ```python
   check_max = lambda a, b: a if a > b else b
   pring(check_max(10, 20))
   ```

**list comprehesions and list genrater difference:**  
differece between the list compreshension and lambda function is list comprehension create the new list or memory allocation but in the lambda function it updates the same list or memory function
