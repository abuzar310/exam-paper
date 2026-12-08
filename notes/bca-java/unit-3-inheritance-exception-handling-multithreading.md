# unit 3 inheritance exception handling multithreading

Text copy of `unit-3-inheritance-exception-handling-multithreading.pdf` (extracted from the PDF's text layer, page by page).

## Page 1

```text
JAVA

UNIT -3: INHERITANCE, EXCEPTION HANDLING AND MULTITHREADED
PROGRAMMING

INHERITANCE:

1. Definition:Inheritance is an important feature of Object-Oriented Programming
(OOP) in which one class acquires the properties and methods of another class.

   ●​ The class whose properties are inherited is called the Superclass / Parent class.
   ●​ The class that inherits the properties is called the Subclass / Child class.
   ●​ In Java, inheritance is achieved using the extends keyword.

2. Basic Diagram
        SUPERCLASS
        (Parent Class)
           │
           │ inherits
           ↓
        SUBCLASS
        (Child Class)

3. Example Diagram
         Animal
        ┌───────────┐
        │ eat()         │
        │ sleep()       │
        └─────┬─────┘
                   │
                extends
                   ↓
                  Dog
        ┌───────────┐
        │ bark()        │
        └───────────┘
Here:

Brunda P, Don Bosco,CTA​   ​    ​      ​     ​      ​      ​     ​          1
```

## Page 2

```text
JAVA

   ●​ Animal → Parent/Superclass
   ●​ Dog → Child/Subclass
   ●​ eat() and sleep() → inherited methods
   ●​ bark() → Dog's own method

4. Syntax
class Parent {
   // properties and methods
}

class Child extends Parent {
   // additional properties and methods
}

5. Example
class Animal {
   void eat() {
     System.out.println("Animal eats");
   }
}

class Dog extends Animal {
   void bark() {
     System.out.println("Dog barks");
   }
}

6. Object Creation
Dog d = new Dog();

d.eat(); // inherited method
d.bark(); // own method

7. Advantages of Inheritance

Brunda P, Don Bosco,CTA​   ​    ​         ​   ​   ​   ​   ​   2
```

## Page 3

```text
JAVA

   ●​ Code Reusability – existing code can be reused.
   ●​ Reduces Code Duplication – common code can be placed in the parent class.
   ●​ Method Overriding – supports runtime polymorphism.
   ●​ Easy Maintenance – common functionality can be maintained in one place.

8. Important Terms
Term                             Meaning

Superclass                       Class whose properties are inherited

Subclass                         Class that inherits properties

Parent Class                     Another name for superclass

Child Class                      Another name for subclass

extends                          Keyword used for class inheritance

Exam Definition

       Inheritance is the mechanism in Java by which one class acquires the
       properties and methods of another class using the extends keyword.

Types of Inheritance in Java

Inheritance in Java is mainly classified into five types based on the relationship
between the parent and child classes.

       Note: Java supports Single, Multilevel, and Hierarchical inheritance
       directly through classes. Java does not support Multiple and Hybrid
       inheritance through classes, but multiple inheritance can be achieved using
       interfaces.

1. Single Inheritance

Brunda P, Don Bosco,CTA​   ​     ​     ​      ​      ​     ​      ​        3
```

## Page 4

```text
JAVA

Definition:Single inheritance is a type of inheritance in which one subclass inherits
the properties and methods of one superclass.

Diagram
   Parent
   ┌───────┐
   │      A
   └───┬───┘
          ↓
   ┌───────┐
   │      B
   └───────┘
   Child

Example
class A {
   void display() {
     System.out.println("Class A");
   }
}

class B extends A {
}

Here, B inherits A.

2. Multilevel Inheritance

Definition:Multilevel inheritance is a type of inheritance in which a class inherits
from another class, which itself is derived from another class.

In simple words, inheritance takes place at more than one level.

Diagram
   A
   │

Brunda P, Don Bosco,CTA​   ​    ​     ​      ​     ​      ​        ​     4
```

## Page 5

```text
JAVA

    ↓
    B
    │
    ↓
    C

Here:

   ●​ A → Parent of B
   ●​ B → Parent of C
   ●​ C → indirectly inherits the properties of A

Example
class A {
   void methodA() {
     System.out.println("Class A");
   }
}

class B extends A {
   void methodB() {
     System.out.println("Class B");
   }
}

class C extends B {
   void methodC() {
     System.out.println("Class C");
   }
}

3. Hierarchical Inheritance

Definition:

Brunda P, Don Bosco,CTA​   ​    ​     ​      ​      ​   ​   ​   5
```

## Page 6

```text
JAVA

Hierarchical inheritance is a type of inheritance in which more than one subclass
inherits the properties and methods from a single superclass.

Diagram
          A
          │
    ┌─────┴─────┐
    ↓           ↓
    B           C

Here, B and C both inherit from A.

Example
class Animal {
   void eat() {
     System.out.println("Animal eats");
   }
}

class Dog extends Animal {
   void bark() {
     System.out.println("Dog barks");
   }
}

class Cat extends Animal {
   void meow() {
     System.out.println("Cat meows");
   }
}

4. Multiple Inheritance

Definition:Multiple inheritance is a type of inheritance in which one subclass inherits
properties and methods from more than one superclass.

Brunda P, Don Bosco,CTA​   ​    ​       ​    ​     ​      ​     ​          6
```

## Page 7

```text
JAVA

Diagram
   A               B
    \          /
     \        /
      ↓       ↓
          C

Here, C inherits from both A and B.

Important Note in Java

Java does not support multiple inheritance using classes.

For example, the following is not allowed:

class A {
}

class B {
}

class C extends A, B { // Not allowed
}

However, Java can achieve multiple inheritance using interfaces.

interface A {
}

interface B {
}

class C implements A, B {
}
5. Hybrid Inheritance

Definition:Hybrid inheritance is a combination of two or more types of inheritance.

Brunda P, Don Bosco,CTA​   ​    ​     ​      ​     ​        ​   ​         7
```

## Page 8

```text
JAVA

For example, it can combine hierarchical and multiple inheritance.

Diagram
          A
          │
    ┌─────┴─────┐
    ↓            ↓
    B            C
    \           /
       \     /
         D

This diagram combines different inheritance structures.

Important Note in Java

Java does not support hybrid inheritance using classes because hybrid inheritance may
involve multiple inheritance, which can create ambiguity.It can, however, be
implemented using interfaces.

Revision Table

Type                 Meaning                                  Java Classes

Single               One parent → one child           ✅ Supported
Multilevel           Parent → Child → Grandchild      ✅ Supported
Hierarchical         One parent → multiple children   ✅ Supported
Multiple             Multiple parents → one child     ❌ Not supported
Hybrid               Combination of two or more types ❌ Not directly supported
Easy Way to Remember
Single       →   A
                 ↓
                 B

Brunda P, Don Bosco,CTA​   ​   ​      ​     ​      ​      ​      ​           8
```

## Page 9

```text
JAVA

Multilevel →       A
                   ↓
                   B
                   ↓
                   C

Hierarchical →    A
                 ↙ ↘
                 B C

Multiple     → A B
               ↘ ↙
                C

Hybrid       → Combination of two or more types

Exam Point

       Java supports single, multilevel and hierarchical inheritance through
       classes. Multiple and hybrid inheritance are not supported through classes,
       but they can be achieved using interfaces.

Java extends is the keyword used to inherit the properties of a class. Following is the
syntax of extends keyword.

Syntax

class Super {
  .....
  .....
}
class Sub extends Super {
  .....
  .....
}

Brunda P, Don Bosco,CTA​   ​     ​     ​      ​     ​     ​      ​         9
```

## Page 10

```text
JAVA

Sample Code
Following is an example demonstrating Java inheritance. In this example, you can
observe two classes namely Calculation and My_Calculation.

Using extends keyword, the My_Calculation inherits the methods addition() and
Subtraction() of the Calculation class.

Copy and paste the following program in a file with name My_Calculation.java

class Calculation {
  int z;
​
  public void addition(int x, int y) {
    z = x + y;
    System.out.println("The sum of the given numbers:"+z);
  }
​
  public void Subtraction(int x, int y) {
    z = x - y;
    System.out.println("The difference between the given numbers:"+z);
  }
}

public class My_Calculation extends Calculation {
  public void multiplication(int x, int y) {
    z = x * y;
    System.out.println("The product of the given numbers:"+z);
  }
​
  public static void main(String args[]) {
    int a = 20, b = 10;
    My_Calculation demo = new My_Calculation();
    demo.addition(a, b);
    demo.Subtraction(a, b);
    demo.multiplication(a, b);
  }
}

Output

Brunda P, Don Bosco,CTA​   ​   ​    ​      ​     ​     ​     ​         10
```

## Page 11

```text
JAVA

Compile and execute the above code as shown below.

javac My_Calculation.java
java My_Calculation

After executing the program, it will produce the following result −

The sum of the given numbers:30
The difference between the given numbers:10
The product of the given numbers:200

In the given program, when an object to My_Calculation class is created, a copy of
the contents of the superclass is made within it. That is why, using the object of the
subclass you can access the members of a superclass.

The Superclass reference variable can hold the subclass object, but using that variable
you can access only the members of the superclass, so to access the members of both
classes it is recommended to always create a reference variable to the subclass.

If you consider the above program, you can instantiate the class as given below. But
using the superclass reference variable ( cal in this case) you cannot call the method
multiplication(), which belongs to the subclass My_Calculation.

Calculation demo = new My_Calculation();
demo.addition(a, b);
demo.Subtraction(a, b);

Multiple Inheritance

Brunda P, Don Bosco,CTA​   ​    ​     ​      ​     ​      ​     ​          11
```

**Figure(s) on this page:** Object of My_Calculation class holds int z, addition(), subtraction() (copy of Calculation object) plus multiplication().

## Page 12

```text
JAVA

Multiple Inheritance is one of the features of object-oriented programming, where a
class (child class) can inherit properties of more than one class (parent class) using the
extends keyword. But Java does not support this to avoid complexity and ambiguity.
It can also create a diamond problem.

Let's understand this, such as when two parent classes have methods with the same
signature, on calling the method, the compiler cannot determine which class method to
call and which class method should be prioritized. It creates ambiguity. This is the
reason Java does not support multiple inheritance through classes.

import java.io.*;

// First Parent Class
class Parent1 {
   void fun() {
     System.out.println("Parent1");
   }
}

// Second Parent Class
class Parent2 {
   void fun() {
     System.out.println("Parent2");
   }
}

// Inheriting Properties of
// Parent1 and Parent2
class Childclass extends Parent1, Parent2 {
   // main method
   public static void main(String args[]) {
      // Creating instance of Test
      Childclass c = new Childclass();

        Childclass.fun();
    }
}

On compiling, the above program gives you the following output.

ERROR!

Brunda P, Don Bosco,CTA​    ​    ​      ​     ​      ​      ​     ​          12
```

## Page 13

```text
JAVA

/tmp/Fawwr7VW64/Main.java:16: error: '{' expected
class Childclass extends Parent1, Parent2
                    ^
1 error
ERROR!
error: compilation failed
But we can still achieve multiple inheritance by using the interfaces. Interfaces
implement the class, not inherit. Now, let's understand how the interface helps in
achieving multiple inheritance.

In the program below, we are achieving multiple inheritance using the abstract method
in the interface -

interface Parent1 {
  void mother();
}
interface Parent2 {
  void father();
}
class Family implements Parent1, Parent2 {
  public void mother() {
    System.out.println("Mothers inherit");
  }
  public void father() {
    System.out.println("Fathers inherit");
  }
}
public class Demo {
  public static void main(String args[]) {
    Family a = new Family();
    a.mother();
    a.father();
  }
}

On compiling, the above program gives you the following output.

Mothers inherit
Fathers inherit

Brunda P, Don Bosco,CTA​   ​   ​     ​       ​    ​     ​     ​          13
```

## Page 14

```text
JAVA

Interfaces

Another way to achieve abstraction in Java, is with interfaces.

An interface is a completely "abstract class" that is used to group related methods
with empty bodies:

interface Animal {
 public void animalSound(); // interface method (does not have a body)
 public void run(); // interface method (does not have a body)

}

To access the interface methods, the interface must be "implemented" (kinda like
inherited) by another class with the implements keyword (instead of extends). The
body of the interface method is provided by the "implement" class:

interface Animal {
  public void animalSound(); // interface method (does not have a body)
  public void sleep(); // interface method (does not have a body)
}

// Pig "implements" the Animal interface
class Pig implements Animal {
  public void animalSound() {
    // The body of animalSound() is provided here
    System.out.println("The pig says: wee wee");
  }
  public void sleep() {
    // The body of sleep() is provided here
    System.out.println("Zzz");
  }
}

class Main {
 public static void main(String[] args) {
   Pig myPig = new Pig(); // Create a Pig object
   myPig.animalSound();
   myPig.sleep();
 }

Brunda P, Don Bosco,CTA​   ​    ​      ​     ​      ​     ​       ​       14
```

## Page 15

```text
    JAVA

    }

Notes on Interfaces:

   ●​ Like abstract classes, interfaces cannot be used to create objects (in the example above,
      it is not possible to create an "Animal" object in the MyMainClass)
   ●​ Interface methods do not have a body - the body is provided by the "implement" class
   ●​ On implementation of an interface, you must override all of its methods
   ●​ Interface methods are by default abstract and public
   ●​ Interface attributes are by default public, static and final
   ●​ An interface cannot contain a constructor (as it cannot be used to create objects)

Why And When To Use Interfaces?

1) To achieve security - hide certain details and only show the important details of an object
(interface).
2) Java does not support "multiple inheritance" (a class can only inherit from one superclass).
However, it can be achieved with interfaces, because the class can implement multiple
interfaces. Note: To implement multiple interfaces, separate them with a comma (see example
below).

    Java Packages & API

    A package in Java is used to group related classes. Think of it as a folder in a file
    directory. We use packages to avoid name conflicts, and to write a better
    maintainable code. Packages are divided into two categories:

        ●​ Built-in Packages (packages from the Java API)
        ●​ User-defined Packages (create your own packages)

    Built-in Packages

    The Java API is a library of prewritten classes that are free to use, included in the Java
    Development Environment.

    Brunda P, Don Bosco,CTA​   ​     ​      ​     ​      ​      ​     ​          15
```

## Page 16

```text
  JAVA

  The library contains components for managing input, database programming, and
  much much more. The complete list can be found at Oracles website:
  https://docs.oracle.com/javase/8/docs/api/.

  The library is divided into packages and classes. Meaning you can either import a
  single class (along with its methods and attributes), or a whole package that contains
  all the classes that belong to the specified package.

  To use a class or a package from the library, you need to use the import keyword:

Syntax

Get your own Java Server

  import package.name.Class; // Import a single class
  import package.name.*; // Import the whole package
  Import a Class

  If you find a class you want to use, for example, the Scanner class, which is used to
  get user input, write the following code:

Example

  import java.util.Scanner;

  In the example above, java.util is a package, while Scanner is a class of the java.util
  package.

  Brunda P, Don Bosco,CTA​    ​   ​     ​      ​     ​      ​     ​          16
```

## Page 17

```text
  JAVA

  To use the Scanner class, create an object of the class and use any of the available
  methods found in the Scanner class documentation. In our example, we will use the
  nextLine() method, which is used to read a complete line:

Example

Using the Scanner class to get user input:

  import java.util.Scanner;

  class Main {
   public static void main(String[] args) {
     Scanner myObj = new Scanner(System.in);
     System.out.println("Enter username");

          String userName = myObj.nextLine();
          System.out.println("Username is: " + userName);
      }
  }
  Import a Package

  There are many packages to choose from. In the previous example, we used the
  Scanner class from the java.util package. This package also contains date and time
  facilities, random-number generator and other utility classes.

  To import a whole package, end the sentence with an asterisk sign (*). The following
  example will import ALL the classes in the java.util package:

  import java.util.*;

  User-defined Packages

  To create your own package, you need to understand that Java uses a file system
  directory to store them. Just like folders on your computer:

  Brunda P, Don Bosco,CTA​      ​     ​     ​     ​     ​   ​   ​         17
```

## Page 18

```text
  JAVA

Example

  └── root
   └── mypack

 └── MyPackageClass.java

  Creating a Package in Java
  Now in order to create a package in java follow the certain steps as described below:
          1.​ First We Should Choose A Name For The Package We Are Going To Create
             And Include. The package command In The first line in the java program
             source code.
          2.​ Further inclusion of classes, interfaces, annotation types, etc that is required
             in the package can be made in the package. For example, the below single
             statement creates a package name called “FirstPackage”.

  Syntax: To declare the name of the package to be created. The package statement
  simply defines in which package the classes defined belong.
  package FirstPackage ;
  Implementation: To Create a Class Inside A Package
          1.​ First Declare The Package Name As The First Statement Of Our Program.
          2.​ Then We Can Include A Class As A Part Of The Package.

  Example 1: Creating a Class Inside a Package
  // Name of package to be created
  package FirstPackage;

  // Class in which the above created package belong to

  Brunda P, Don Bosco,CTA​    ​     ​      ​      ​      ​     ​      ​          18
```

## Page 19

```text
JAVA

class Welcome {
   // main driver method
   public static void main(String[] args)
   {
      // Print statement for the successful
      // compilation and execution of the program
      System.out.println(
         "This Is The First Program Geeks For Geeks..");
   }
}

So Inorder to generate the above-desired output first do use the commands as
specified use the following specified commands

Procedure to Generate Output:
1. Compile the Welcome.java file:
Command: javac Welcome.java
2. This command creates a Welcome.class file. To place the class file in the
appropriate package directory, use:
Command: javac -d . Welcome.java (optional)
3. This command will create a new folder called FirstPackage. To run the class, use:
Command: java FirstPackage.Welcome
Output: The Above Will Give The Final Output Of The Example Program.

Three Ways to Access a Package

1. Importing a Single Class

This is the most common and efficient approach. It targets only the precise class you
need, keeping your code clean and readable.

Brunda P, Don Bosco,CTA​   ​    ​     ​      ​     ​       ​    ​          19
```

## Page 20

```text
JAVA

java
import java.util.Scanner; // Imports only the Scanner class

public class Main {
    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.getenv(""));
    }
}

2. Importing an Entire Package (Using Wildcards)

You can use the wildcard * to make every class and interface inside a target package
accessible.

    ●​ Note: This does not import sub-packages. For example, import java.util.*;
       will not import classes inside java.util.concurrent.
    ●​ java

import java.util.*; // Imports all classes inside java.util

public class Main {
    public static void main(String[] args) {
        ArrayList<String> list = new ArrayList<>(); // Accessible directly
    }
}

3. Using the Fully Qualified Name

Brunda P, Don Bosco,CTA​    ​     ​      ​      ​      ​      ​   ​          20
```

## Page 21

```text
JAVA

If you do not want to use an import statement, or if you have a naming conflict (e.g.,
two different packages containing a class with the same name), you can type out the
absolute path directly in your code.

java
public class Main {
    public static void main(String[] args) {
        // Accessing the class without an import statement
        java.util.Vector vector = new java.util.Vector();
    }
}

Using Packages in Java

Definition:A package in Java is a collection of classes, interfaces, and
sub-packages that are grouped together.

Packages are used to:

    ●​ Organize classes and interfaces.
    ●​ Avoid naming conflicts.
    ●​ Provide access protection.
    ●​ Make programs easier to maintain.

Creating a Package

The package statement is used to create a package.

package mypack;

public class Test {
  public void show() {
     System.out.println("Hello");
  }

Brunda P, Don Bosco,CTA​     ​      ​     ​      ​      ​    ​   ​        21
```

## Page 22

```text
JAVA

}

Using a Package

The import statement is used to use classes from another package.

import mypack.Test;

class Demo {
   public static void main(String args[]) {
     Test t = new Test();
     t.show();
   }
}

Diagram
    Package
    ┌─────────┐
    │ Test      │
    │ Class     │
    └────┬────┘
            │
         import
            ↓
    ┌─────────┐
    │ Demo      │
    │ Class     │
    └─────────┘

Exam Answer

       A package is a collection of related classes and interfaces. Packages are
       used to organize classes, avoid naming conflicts, and provide access
       protection. The package statement is used to create a package and the
       import statement is used to use classes from a package.

Java Exception Handling

Brunda P, Don Bosco,CTA​   ​     ​      ​     ​    ​     ​     ​         22
```

## Page 23

```text
JAVA

Exception handling in Java is a mechanism used to handle exceptional conditions that
occur during program execution. It helps prevent the program from terminating
unexpectedly and allows developers to provide appropriate recovery or error-handling
logic.
       ●​ Separates error-handling code from normal program logic.
       ●​ Helps maintain the normal flow of program execution.
       ●​ Supports handling of both checked and unchecked exceptions.

Java Exception Hierarchy
In Java, all exceptions and errors are subclasses of the Throwable class. It has two
main branches
       1.​ Exception.
       2.​ Error

Types of Java Exceptions
Java defines several types of exceptions that relate to its various class libraries. Java
also allows users to define their exceptions.

Brunda P, Don Bosco,CTA​   ​    ​      ​      ​     ​      ​     ​           23
```

**Figure(s) on this page:** Exception hierarchy: Object → Throwable → Error (unchecked) and Exception → Run-Time (unchecked) and Compile-Time (checked).

## Page 24

```text
JAVA

1. Built-in Exception

Built-in Exception are pre-defined exception classes provided by Java to handle
common errors during program execution. There are two type of built-in exception in
java.
       ●​ Checked Exception: These exceptions are checked at compile time, forcing
          the programmer to handle them explicitly.
       ●​ Unchecked Exception: These exceptions are checked at runtime and do not
          require explicit handling at compile time.

2. User-Defined Exception

Sometimes, the built-in exceptions in Java are not able to describe a certain situation.
In such cases, users can also create exceptions, which are called "user-defined
Exceptions".
Basic try-catch
      ●​ The try block contains code that might throw an exception,
       ●​ The catch block handles the exception if it occurs.

Brunda P, Don Bosco,CTA​   ​     ​     ​      ​        ​   ​     ​          24
```

**Figure(s) on this page:** Types of Exceptions: User-Defined Exception and Built-in Exception. Built-in → Checked (ClassNotFoundException, InterruptedException, IOException, InstantiationException, SQLException, FileNotFoundException) and Unchecked (ArithmeticException, ClassCastException, NullPointerException, ArrayIndexOutOfBoundsException, ArrayStoreException, IllegalThreadStateException).

## Page 25

```text
JAVA

class Geeks{
   public static void main(String[] args) {

       int n = 10;
       int m = 0;

       try {
          int ans = n / m;
          System.out.println("Answer: " + ans);
       } catch (ArithmeticException e){
          System.out.println("Error: Division by 0!");
       }
  }
}
Output
Error: Division by 0!

Explanation: The division operation throws an ArithmeticException. The matching
catch block catches the exception and prints an appropriate message instead of
allowing the program to terminate abruptly.
Finally Block
The finally block is used to execute cleanup code after try and catch. It normally
executes whether an exception occurs or not. Finally may not execute in cases like:
        ●​ System.exit()
        ●​ JVM crash
        ●​ infinite loop before finally

class FinallyExample {
   public static void main(String[] args) {

       int[] numbers = {1, 2, 3};

Brunda P, Don Bosco,CTA​    ​       ​     ​    ​         ​   ​   ​     25
```

## Page 26

```text
JAVA

       try {
          System.out.println(numbers[5]);
       } catch (ArrayIndexOutOfBoundsException e) {
          System.out.println("Exception caught.");
       } finally {
          System.out.println("Finally block executed.");
       }

       System.out.println("Program continues...");
  }
}
Exception caught.
Finally block executed.
Program continues...

Nested try-catch

In Java, you can place one try-catch block inside another to handle exceptions at
multiple levels.
public class NestedTryExample {
  public static void main(String[] args) {
    try {
       System.out.println("Outer try block");
       try {
          int a = 10 / 0; // This causes ArithmeticException
       } catch (ArithmeticException e) {
          System.out.println("Inner catch: " + e);
       }
       String str = null;
       System.out.println(str.length()); // This causes NullPointerException
    } catch (NullPointerException e) {
       System.out.println("Outer catch: " + e);
    }

Brunda P, Don Bosco,CTA​   ​      ​     ​      ​     ​     ​    ​          26
```

## Page 27

```text
JAVA

    }
}

Output
Outer try block
Inner catch: java.lang.ArithmeticException: / by zero
Outer catch: java.lang.NullPointerException: Cannot invoke "String.length()" because
"<local1>" is null

Explanation: The inner try-catch handles the ArithmeticException. Later, the outer
try encounters a NullPointerException, which is handled by the outer catch.

Handling Multiple Exception

We can handle multiple types of exceptions in Java by using multiple catch blocks,
each catching a different type of exception.
try {

    // Code that may throw an exception

} catch (ArithmeticException e) {

    // Code to handle the exception

} catch(ArrayIndexOutOfBoundsException e){

    // Code to handle the another exception

}catch(NumberFormatException e){

        // Code to handle the another exception
}

Brunda P, Don Bosco,CTA​      ​     ​      ​      ​   ​   ​   ​         27
```

## Page 28

```text
JAVA

Methods to Print the Exception Information
     ●​ printStackTrace(): Prints the full stack trace of the exception, including the
        name, message and location of the error.
     ●​ toString(): Prints exception information in the format of the Name of the
        exception.
     ●​ getMessage() : Prints the description of the exception

How Does JVM Handle an Exception?
When an Exception occurs, the JVM creates an exception object containing the error
name, description, and program state. Throwing an exception means creating an
exception object and transferring control to the nearest appropriate exception handler
using the throw keyword. There might be a list of the methods that had been called to
get to the method where an exception occurred. This ordered list of methods is called
call stack. Now the following procedure will happen:
       ●​ The run-time system searches the call stack for an exception handler
       ●​ It starts searching from the method where the exception occurred and
          proceeds backward through the call stack.
       ●​ If a handler is found, the exception is passed to it.
       ●​ If no handler is found, the default exception handler terminates the program
          and prints the stack trace.

Exception in thread "abc" Name of Exception : Description​
 // Call Stack

Internal Working of try-catch Block:
       ●​ JVM executes code inside the try block.
       ●​ If an exception occurs, remaining try code is skipped and JVM searches for
          a matching catch block.
       ●​ If found, the catch block executes.

Brunda P, Don Bosco,CTA​   ​      ​      ​      ​     ​      ​    ​        28
```

## Page 29

```text
JAVA

       ●​ Control then moves to the finally block (if present).
       ●​ If no matching catch is found, the exception is handled by JVM’s default
          handler.
       ●​ The finally block always executes, whether an exception occurs or not.

throw and throws in Java
     ●​ throw is used to explicitly throw an exception.
       ●​ throws is used to declare exceptions in a method signature.

throw Keyword
The throw keyword in Java is used to explicitly throw an exception from a method or
any block of code. We can throw either checked or unchecked exception. The throw
keyword is mainly used to throw custom exceptions.
       ●​ Written inside a method or block.
       ●​ Stops program execution immediately after execution.

Syntax:
throw new ExceptionName("message");

Example: This example demonstrates where an exception is thrown, caught and
rethrown inside a method.
class check {
   static void fun()
   {
      try {
         throw new NullPointerException("demo");
      }
      catch (NullPointerException e) {
         System.out.println("Caught inside fun().");
         throw e; // rethrowing the exception
      }

Brunda P, Don Bosco,CTA​   ​     ​     ​      ​        ​   ​      ​       29
```

## Page 30

```text
JAVA

  }

  public static void main(String args[])
  {
    try {
       fun();
    }
    catch (NullPointerException e) {
       System.out.println("Caught in main.");
    } } }
Output

Caught inside fun().

Caught in main.
Explanation: The above example demonstrates the use of the throw keyword to
explicitly throw a NullPointerException. The exception is caught inside the fun()
method and rethrown, where it is then caught in the main() method.
Example: Throwing an arithmetic exception
class Arith {
   public static void main(String[] args){
     int numerator = 1;
     int denominator = 0;

       if (denominator == 0) {
          // Manually throw an ArithmeticException
          throw new ArithmeticException("Cannot divide by zero");
       } else {
          System.out.println(numerator / denominator);
       }
  }
}
Output:
Hangup (SIGHUP)

Brunda P, Don Bosco,CTA​   ​     ​     ​     ​    ​      ​     ​      30
```

## Page 31

```text
JAVA

Exception in thread "main" java.lang.ArithmeticException: Cannot divide by zero at
Geeks.main(Geeks.java:9)
Explanation: The above example demonstrates an exception using throw, where an
ArithmeticException is explicitly thrown due to division by zero.
throws Keyword
throws is a keyword in Java that is used in the signature of a method to indicate that
this method might throw one of the listed type exceptions. The caller to these methods
has to handle the exception using a try-catch block.
       ●​ Declares possible exceptions.
       ●​ Mainly used with checked exceptions.

Syntax:
returnType methodName() throws ExceptionName

Example 1: Unhandled Checked Exception
class Hello {
   public static void main(String[] args)
   {
     Thread.sleep(10000);
     System.out.println("Hello Hello");
   }
}

Output:
error: unreported exception InterruptedException; must be caught or declared to be
thrown
Explanation: Thread.sleep() declares that it may throw an InterruptedException,
which is a checked exception. Therefore, the compiler requires the exception to be
either handled using a try-catch block or declared using throws. Since the program
does neither, it results in a compilation error.

Brunda P, Don Bosco,CTA​   ​    ​      ​    ​      ​     ​     ​          31
```

## Page 32

```text
        JAVA

        throw vs throws
        The main differences between throw and throws in Java are as follows:

throw                                            throws

                                                 Used to declare exceptions that a method
Used to explicitly throw an exception.
                                                 may throw.

Written inside a method or block.                Written in the method signature.

Throws one Throwable object/reference at a
                                                 Can declare multiple exception types.
time.

Followed by a Throwable expression/reference.    Followed by exception class names.

Can throw a newly created or an existing         Does not itself create or throw an exception
exception object.                                object.

        Brunda P, Don Bosco,CTA​   ​     ​   ​     ​      ​     ​     ​         32
```

## Page 33

```text
       JAVA

Transfers control when the exception is thrown.     Only declares that an exception may occur.

Can be used to throw checked and unchecked          Commonly      used       to   declare   checked
exceptions.                                         exceptions.

Requires a Throwable object/reference to be         Does not require an exception object to be
thrown.                                             created.

Example: throw new IOException(); or throw
                                                    Example: void test() throws IOException
e;

       Threads in Java:
       thread is the smallest unit of execution within a process. It allows a program to
       perform multiple operations concurrently (multithreading), which maximizes CPU
       utilization and keeps applications responsive during background tasks. Every Java
       program has at least one thread: the main thread, which is automatically created by
       the Java Virtual Machine (JVM) to execute the main() method
       Creating a Thread

       There are two ways to create a thread.

       It can be created by extending the Thread class and overriding its run() method:

        Syntax

       Brunda P, Don Bosco,CTA​   ​    ​        ​    ​     ​      ​      ​            33
```

## Page 34

```text
  JAVA

  public class Main extends Thread {
   public void run() {
    System.out.println("This code is running in a thread");
   }}

  Another way to create a thread is to implement the Runnable interface:

Implement Syntax

  public class Main implements Runnable {

      public void run() {

       System.out.println("This code is running in a thread");

      }}

Running Threads
     ●​ If the class extends the Thread class, the thread can be run by creating an instance
        of the class and call its start() method:

  public class Main extends Thread {
   public static void main(String[] args) {
     Main thread = new Main();
     thread.start();
     System.out.println("This code is outside of the thread");
   }
   public void run() {
     System.out.println("This code is running in a thread");
   }

  }

  If the class implements the Runnable interface, the thread can be run by passing an
  instance of the class to a Thread object's constructor and then calling the thread's
  start() method:

  Brunda P, Don Bosco,CTA​    ​     ​      ​     ​      ​        ​   ​       34
```

## Page 35

```text
JAVA

Implement Example
public class Main implements Runnable {
 public static void main(String[] args) {
   Main obj = new Main();
   Thread thread = new Thread(obj);
   thread.start();
   System.out.println("This code is outside of the thread");
 }
 public void run() {
   System.out.println("This code is running in a thread");
 }

}

Differences between "extending" and "implementing" Threads

The major difference is that when a class extends the Thread class, you cannot extend
any other class, but by implementing the Runnable interface, it is possible to extend
from another class as well, like: class MyClass extends OtherClass implements
Runnable.

Life Cycle of a Thread in Java:
The life cycle of a thread in Java refers to the various states a thread goes through. For
example, a thread is born, started, runs, and then dies. Thread class defines the life
cycle and various states of a thread.

Flow Chart of Java Thread Life Cycle
The following diagram shows the complete life cycle of a thread.

Brunda P, Don Bosco,CTA​   ​     ​      ​     ​      ​      ​     ​          35
```

## Page 36

```text
JAVA

Following are the stages of the life cycle −

   ●​ New − A new thread begins its life cycle in the new state. It remains in this
       state until the program starts the thread. It is also referred to as a born thread.
   ●​ Runnable − After a newly born thread is started, the thread becomes runnable.
       A thread in this state is considered to be executing its task.
   ●​ Waiting − Sometimes, a thread transitions to the waiting state while the thread
       waits for another thread to perform a task. A thread transitions back to the
       runnable state only when another thread signals the waiting thread to continue
       executing.
   ●​ Timed Waiting − A runnable thread can enter the timed waiting state for a
       specified interval of time. A thread in this state transitions back to the runnable
       state when that time interval expires or when the event it is waiting for occurs.
   ●​ Terminated (Dead) − A runnable thread enters the terminated state when it
       completes its task or otherwise terminates.

Java Example for Demonstrating Thread States
In this example, we're creating two threads by extending the Thread class. We're
printing each state of the thread. When a thread object is created, its state is NEW;
when start() method is called, state is START; when run() method is called, state is
RUNNING; When a thread finishes processing the run() method, it goes to DEAD
state.

Brunda P, Don Bosco,CTA​   ​      ​      ​     ​      ​      ​      ​          36
```

**Figure(s) on this page:** Thread life cycle: New Thread() → New → start() → Runnable → run() → Running → sleep(), wait() → Waiting; Running → end of execution → Dead; New → Dead; Waiting → Dead.

## Page 37

```text
JAVA

package com.tutorialspoint;
class ThreadDemo extends Thread {
  private Thread t;
  private String threadName;
  ThreadDemo( String name) {
    threadName = name;
    System.out.println("Thread: " + threadName + ", " + "State: New");
  }
  public void run() {
    System.out.println("Thread: " + threadName + ", " + "State: Running");
    for(int i = 4; i > 0; i--) {
       System.out.println("Thread: " + threadName + ", " + i);
    }
    System.out.println("Thread: " + threadName + ", " + "State: Dead");
  }
  public void start () {
    System.out.println("Thread: " + threadName + ", " + "State: Start");
    if (t == null) {
       t = new Thread (this, threadName);
       t.start ();
    } }}
public class TestThread {
  public static void main(String args[]) {
    ThreadDemo thread1 = new ThreadDemo( "Thread-1");
    ThreadDemo thread2 = new ThreadDemo( "Thread-2");
    thread1.start();
    thread2.start();
  } }

Multithreading in Java
Multithreading in Java is a feature that enables a program to run multiple threads
simultaneously, allowing tasks to execute in parallel and utilize the CPU more
efficiently. A thread is a lightweight, independent unit of execution inside a program
(process).

Brunda P, Don Bosco,CTA​   ​   ​      ​     ​     ​      ​     ​          37
```

## Page 38

```text
JAVA

       ●​ Threads allow parallel execution of tasks.
       ●​ A process can have multiple threads.
       ●​ Each thread runs independently but shares the same memory.

Extending Thread Class in Java — Short Notes

Definition
       ​A thread can be created in Java by extending the Thread class and overriding
        the run() method.
       ​The start() method is then used to begin the execution of the thread.

Diagram
    Thread Class
        │
      extends
        ↓
    MyThread Class
        │
     run() method
        ↓
    Thread Execution

Small Java Program
class MyThread extends Thread {

Brunda P, Don Bosco,CTA​   ​    ​      ​     ​         ​   ​   ​        38
```

**Figure(s) on this page:** Main Program (Restaurant Manager) starts multiple threads (chefs): Thread 1 (Chef A) … Thread 4 (Chef D), each run() executes → Concurrent Execution.

## Page 39

```text
JAVA

    public void run() {
      System.out.println("Thread is running");
    }

    public static void main(String args[]) {
      MyThread t = new MyThread();
      t.start();
    }
}

Output
Thread is running

Important Points

    ●​ extends Thread → creates a subclass of Thread.
    ●​ run() → contains the code executed by the thread.
    ●​ start() → starts the thread and internally invokes run().

Exam Answer

       A thread can be created by extending the Thread class and overriding its run()
       method. The start() method is used to begin the execution of the thread.

Brunda P, Don Bosco,CTA​   ​      ​      ​     ​      ​     ​      ​          39
```

## Page 40

```text
JAVA

Advantages of Multithreading
   ●​ Improved performance: Better CPU utilization by executing multiple tasks
      simultaneously.
   ●​ Better responsiveness: Keeps applications active and interactive during heavy
      background processing.
   ●​ Resource sharing: Threads share the same memory space and resources within
      a process.
   ●​ Simultaneous execution: Allows parallel processing of independent operations
      to save time.
   ●​ Efficient communication: Thread-to-thread communication is faster than
      process-to-process communication.

Drawbacks of Multithreading
   ●​ Complex debugging: Testing and fixing multithreaded code is notoriously
      difficult.

Brunda P, Don Bosco,CTA​   ​   ​    ​      ​     ​     ​     ​         40
```

**Figure(s) on this page:** Table, Thread class vs Runnable interface:
| Aspect | Thread class | Runnable interface |
|---|---|---|
| Inheritance | Requires extending the Thread class | Can be used with other classes (no inheritance restriction) |
| Design | Mixes task definition and thread control | Separates task from thread management (better design) |
| Reusability | Less reusable – tied to thread logic | Highly reusable – can be reused with different threads |
| Multiple inheritance | Not possible (Java doesn't support multiple inheritance) | Possible – allows extending another class |
| Flexibility | Less flexible | More flexible and decoupled |
| Recommended use | Simple tasks where extending is okay | Real-world applications, concurrent tasks |
| Object creation | Subclass of Thread object runs the task | Runnable object passed to Thread constructor |

## Page 41

```text
JAVA

    ●​ Deadlock risks: Occurs when threads block each other permanently while
       waiting for resources.
    ●​ Race conditions: Happens when multiple threads access shared data
       concurrently without proper synchronization.
    ●​ Overhead costs: Context switching between threads consumes significant CPU
       memory and time.
    ●​ Unpredictable execution: Thread scheduling depends on the OS and can cause
       inconsistent behavior.

Issues Related to Multithreading:

Problems in Multithreading in Java — Short Notes

Multithreading allows multiple threads to execute simultaneously. However,
improper sharing of resources can cause problems.

1. Race Condition

Definition: A race condition occurs when two or more threads access and modify
the same data at the same time, producing an incorrect result.

Example
class Counter {
   int count = 0;

    synchronized void increment() {
      count++;
    }
}

Solution: Use synchronized, locks, or atomic classes.

2. Memory Consistency Problem

Definition: A thread may read an old value of a shared variable instead of the latest
value.

Brunda P, Don Bosco,CTA​   ​    ​     ​     ​     ​     ​      ​         41
```

## Page 42

```text
JAVA

Solution

Use the volatile keyword when appropriate.

volatile boolean running = true;

3. Deadlock

Definition: Deadlock occurs when two or more threads wait for each other
forever, so none of them can continue.

Diagram
Thread A → Lock 1 → waits for Lock 2
Thread B → Lock 2 → waits for Lock 1

    ↓
   DEADLOCK

Solution: Acquire locks in a fixed order and avoid unnecessary locks.

4. Starvation

Definition: Starvation occurs when a thread does not get enough CPU time or
access to a resource because other threads continuously get preference.

Solution: Use fair locking and proper thread scheduling.

5. Livelock

Definition: In livelock, threads are active but keep responding to each other
without making any progress.

Solution: Use delays or back-off mechanisms.

6. Thread-Safety Problem

Definition: A thread-safety problem occurs when multiple threads access shared
data incorrectly, causing unexpected results.

Brunda P, Don Bosco,CTA​   ​       ​   ​     ​    ​        ​   ​        42
```

## Page 43

```text
JAVA

Solution: Use thread-safe           classes   such       as       ConcurrentHashMap   and
CopyOnWriteArrayList.

       Easy Revision
Problem                Simple Meaning

Race Condition         Threads modify same data at the
                       same time

Memory                 Thread sees an old value
Consistency

Deadlock               Threads wait for each other forever

Starvation             A thread waits too long for a
                       resource

Livelock               Threads work but make no progress

Thread Safety          Shared data is not properly protected

One-Line Exam Answer

       The major problems in Java multithreading are race conditions, memory
       consistency errors, deadlock, starvation, livelock, and thread-safety
       problems. These can be controlled using synchronization, locks, volatile,
       and thread-safe classes.

Java - Thread Synchronization

Need for Thread Synchronization?
When we start two or more threads within a program, there may be a situation when
multiple threads try to access the same resource and finally they can produce
unforeseen results due to concurrency issues.

Brunda P, Don Bosco,CTA​   ​    ​      ​      ​      ​        ​       ​        43
```

## Page 44

```text
JAVA

       So there is a need to synchronize the action of multiple threads and make
       sure that only one thread can access the resource at a given point in time.
       This is implemented using a concept called monitors.

Thread Synchronization in Java
Java programming language provides a very handy way of creating threads and
synchronizing their tasks by using synchronized blocks. You keep shared resources
within this block. Following is the general form of the synchronized statement −

Syntax

       synchronized(objectidentifier) {

           // Access shared variables and other shared resources

       }

Multithreading Example with Thread Synchronization
Here is the same example which prints counter value in sequence and every time we
run it, it produces the same result.

       class PrintDemo {
         public void printCount() {
           try {
             for(int i = 5; i > 0; i--) {
               System.out.println("Counter --- " + i );
             }
           } catch (Exception e) {
             System.out.println("Thread interrupted.");
           }
         }
       }

       class ThreadDemo extends Thread {
         private Thread t;
         private String threadName;
         PrintDemo PD;

Brunda P, Don Bosco,CTA​     ​     ​      ​     ​      ​     ​     ​       44
```

## Page 45

```text
JAVA

           ThreadDemo( String name, PrintDemo pd) {
             threadName = name;
             PD = pd;
           }

           public void run() {
             synchronized(PD) {
               PD.printCount();
             }
             System.out.println("Thread " + threadName + " exiting.");
           }

           public void start () {
             System.out.println("Starting " + threadName );
             if (t == null) {
                t = new Thread (this, threadName);
                t.start ();
             }
           }
       }

       public class TestThread {

           public static void main(String args[]) {
             PrintDemo PD = new PrintDemo();

            ThreadDemo T1 = new ThreadDemo( "Thread - 1 ", PD );
            ThreadDemo T2 = new ThreadDemo( "Thread - 2 ", PD );

            T1.start();
            T2.start();

            // wait for threads to end
            try {
               T1.join();
               T2.join();
            } catch ( Exception e) {
               System.out.println("Interrupted");
            }

Brunda P, Don Bosco,CTA​      ​     ​      ​        ​   ​     ​   ​      45
```

## Page 46

```text
JAVA

         }
     }
This produces the same result every time you run this program −

Output

       Starting Thread - 1

       Starting Thread - 2

       Counter --- 5

       Counter --- 4

       Counter --- 3

       Counter --- 2

       Counter --- 1

       Thread Thread - 1 exiting.

       Counter --- 5

       Counter --- 4

       Counter --- 3

       Counter --- 2

       Counter --- 1

Thread Thread - 2 exiting.

Brunda P, Don Bosco,CTA​     ​   ​   ​     ​      ​     ​     ​   46
```

