

## Python questions

### **Data Types**

* **What are the main built-in data types in Python?**
	- INT, string, Boolean, float
* **What is the difference between mutable and immutable data types?**
	* Mutable can be altered in itself without changing the whole object, immutable cannot be internally changed
* **Can you give examples of mutable and immutable objects?**
	* Mutable - lists, dictionaries, Immutable - Tuples 
* **What is the difference between a string, integer, and float?**
	* String are characters without meaning, Integers are whole values with no decimals, Floats contain decimal and Integer components
* **When might you choose to use a tuple instead of a list?**
	* Tuples are immutable, so cannot be changed once created

### **Lists and Collections**

* **What is a list, and when would you use one?**
	* A set of items of any data type, would use one to contain multiple data points, e.g. list of prime numbers
* **What are some common operations you can perform on a list?**
	* Append, Pop, Remove, Insert, Clear
* **How does a list differ from a tuple?**
	* Lists [] mutable, tuples [] immutable, so cannot be changed
* **What is the difference between a list and a dictionary?**
	- Dictionaries have callable pieces of information using names and can grant more information related to it
* **What are the advantages of using a set?**
	* Unique entries only, cannot repeat anything

### **Dictionaries**

* **How would you describe a dictionary to someone new to programming?**
	* A dictionary contains entries of specific categories per entry, e.g. name, age, height
* **What are keys and values in a dictionary?**
	* Keys are the unique callable values, Values are the relevant pieces of information related to a key
* **Why are dictionary keys required to be unique?**
	* So you can call different information related to different points
* **In what business scenarios might dictionaries be particularly useful?**
	* Creating databases of information about clients, employees, customers, etc.
* **What are some advantages of dictionaries over lists?**
	* Contains more information per point than lists only containing 1
* **What types of values can be used as dictionary keys?**
	* Float, Integer, String, as long as its unique
* **What happens if you try to access a dictionary key that does not exist?**
	- Returns "key error"

### **Control Flow**

* **What is control flow in programming?**
	* The order of an programme running, functions, instructions, statements etc.
	* Running a programme until something is met, end of a list, game = False etc.
* **What is the purpose of an if statement?**
	* To check if a condition is satisfied
* **When would you use if, elif, and else together?**
	* if -> elif -> else
* **What is the difference between a for loop and a while loop?**
	* For loop checks can check items in a collection, and a while loop only runs while a condition is satisfied
* **What are some risks associated with using while loops?**
	* If condition is never broken code will run forever
* **What is an infinite loop, and how can it happen?**
	* When a while loop condition is never broken, the code does infinite checks of the loop
* **What is the purpose of the break statement?**
	* To escape a loop early if a separate event occurs
* **What is the purpose of the continue statement?**
	* To continue the loop and ignore where it would usually end
* **Can you explain the difference between break and continue?**
	* Break leaves a loop, continue allows it to keep going

### **Functions**

* **What is a function?**
	* A section that based on input gives an output
* **Why are functions useful?**
	* Can be written elsewhere and called upon
* **What is the difference between defining a function and calling a function?**
	* Defining creates the function and dictates what to do with the output, calling it inputs the values and gets the output
* **What are function parameters?**
	* The input the function requires
* **What are function arguments?**
	* The actual inputted values for each parameter
* **What is a return value?**
	* The outputted value at the end of the function
* **Why is returning a value often more useful than simply printing it?**
	* Can be used in further calculation and programmes
* **What are some benefits of breaking a large program into smaller functions?**
	* Makes it simpler to view and check individual programmes do what you want
* **Can a function call another function? Why might you do this?**
	* Simplify longer functions into shorter easily checked chunks

### **Understanding and Reasoning**

* **What is the difference between a syntax error and a logical error?**
	* Syntax is an error in the code spelling, logical error is an error in how a method is done or action is completed
* **Have you encountered any bugs while learning Python? How did you identify and fix them?** 
	* Yes, and I identify them by isolating code blocks and fix them by checking over and testing continuously
* **What does "Don't Repeat Yourself" (DRY) mean, and how do functions help achieve it?**
	* Do not repeat unnecessary programming, functions can be called to run large code multiple times 
* **What makes code maintainable and easy to read?**
	* Commenting, spacing, consistent gaps, functions where possible
* **If you inherited a Python script written by someone else, what would you look for first to understand how it works?**
	* Comments and any other information 

### **OOP**

**Classes and Objects**

1. **What is Object-Oriented Programming (OOP)?**
	1. Using classes and objects with attributes and methods to represent items of data to model real-world entities
2. **What are the advantages of OOP compared to procedural programming?**
	1. Reduces repeated 
3. **What is the difference between a class and an object?**
	1. Class is the template, object is the item created using the template
4. **How do you create an object from a class?**
	1. Call the class and input any arguments for the parameters specified
5. **What is an instance of a class?**
	1. An object at the point of creation
6. **What is the purpose of the `__init__()` method?**
	1. Initialising any data that is specified in the class or arguments
7. **What does the `self` keyword represent?**
	1. The class or object being created
8. **What is the difference between an attribute and a method?**
	1. Attribute is an pre-created data point in a class and the method is the function you can call as part of the class
9. **What is the difference between instance variables and class variables?**
	1. Instance variables are unique to the object and class variables are the variables specified in the class definition and are shared over the whole class
10. **How would you refactor procedural code into an OOP solution?**
	1. Create classes that contain the information and the functions in the procedural code
11. **When is OOP the wrong choice?**
	1. Small projects that have few objects required, simple loops, simple code

**Encapsulation**

1. **What is encapsulation?**
	1. Hiding any attributes or data that you intend to not be altered as part of the class, (\_... \_\_...
2. **Why is encapsulation important?**
	1. Allows for the user to be intended to not interact with certain variables without calling methods or functions to do that for them
3. **How does Python implement private attributes?**
		\_... \_\_...
		
**Inheritance**

1. **What is inheritance?**
	1. Using a larger overheading class and subclasses that call upon common attributes and methods
2. **Why is inheritance useful?**
	1. Simplifies creating multiple objects with differing methods and allows for different input/outputs
3. **What happens when a child class overrides a parent method?**
	1. The same method grants a different output for the same method in the parent class
**Polymorphism**

1. **What is polymorphism?**
	1. The same method resulting in different outputs for different objects
2. **How does polymorphism improve code flexibility?**
	1. Allows for the same method to apply to several objects, and grant different outputs for what you want it to do per object

**Abstraction**

1. **What is abstraction?**
	1. Not needing to access the attributes and methods to change values, or implement methods
2. **How is abstraction different from encapsulation?**
	1. Encapsulation hides attributes, abstractions reduces complexity, no need to know how methods work to use them

