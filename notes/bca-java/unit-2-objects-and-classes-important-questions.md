# unit 2 objects and classes important questions

Text copy of `unit-2-objects-and-classes-important-questions.pdf` (extracted from the PDF's text layer, page by page).

## Page 1

```text
JAVA PROGRAMMING

UNIT 2: OBJECTS AND CLASSES(important questions with answers)

   1.​ Define objects and classes with examples.

A Java class is the template from which objects are created. It is a blueprint for an
object. A class is created using the keyword class.

Classes can contain methods, which are actions that the class can perform, and
fields, which are variables that contain data used by the class. When we create a
new object, we create an instance of a class.

Explanation of Components:
   ●​ modifiers: These are keywords like public, private, protected, static, final,
      abstract, etc., that control the visibility and behavior of the class, its
      variables, and its methods.
   ●​ class keyword: This keyword is mandatory and indicates that you are
      defining a class.
   ●​ ClassName: This is the name you give to your class. By convention, class
      names start with an uppercase letter and follow PascalCase (e.g., MyClass,
      Car, Student).
   ●​ extends SuperclassName (optional): If your class inherits from another class
      (its superclass), you use the extends keyword followed by the superclass
      name.
   ●​ implements InterfaceName1, InterfaceName2, ... (optional): If your class
      implements one or more interfaces, you use the implements keyword
      followed by a comma-separated list of interface names.
   ●​ Curly braces {}: These define the class body, which contains its members
      (variables, constructors, and methods).
   ●​ Instance variables: These are variables that define the state or attributes of
      an object of the class. They are declared with a data type and a name.
   ●​ Constructors: Special methods used to initialize new objects of the class.
      They have the same name as the class and do not have a return type.
   ●​ Methods: These define the actions or behaviors that objects of the class can
      perform. They have a return type, a name, and can accept parameters.

access_modifier class<class_name> {
  data member;
  method;
  constructor;
  nested class;

Brunda P, Don Bosco, Chitradurga​ ​    ​     ​      ​     ​      ​     ​      1
```

## Page 2

```text
JAVA PROGRAMMING

  interface
  ;
}
Class declaration in java

Properties of Java Classes
   ➢​A class does not take any byte of memory.
   ➢​A class is just like a real-world entity, but it is not a real-world entity. It's a
      blueprint where we specify the functionalities.
   ➢​A class contains mainly two things: Methods and Data Members.
   ➢​A class can also be a nested class.
   ➢​Classes follow all of the rules of OOPs such as inheritance, encapsulation,
      abstraction, etc.

CREATING OBJECTS:
       An object in java is essentially a block of memory that contains space to
store all the instance variable.Objects in java are created using the new operation or
operator or keyword.
The new operator creates an object of the specified class and returns a reference to
that object.

Example:

Rectangle rect1; // Declare the object.
Rect1 = new Rectangle(); // instantiate the object.

Brunda P, Don Bosco, Chitradurga​ ​     ​      ​      ​     ​      ​      ​      2
```

**Figure(s) on this page:** Class structure: `public class Vehicle { private int doors; private int speed; private String color; public void run(){ //Run method implementation } }`, labelled Access Modifier, Class Name, Class Members – Instance Variables, Class Members – Instance Method, Class Body.

## Page 3

```text
JAVA PROGRAMMING

The first statement declares a variable to hold the object reference.
The second one actually assigns the object reference to the variable.
Both statements can be combined into one.

Rectangle rect1 = new Rectangle();

Accessing Class Members:
  ★​Every object contains its own set of variables.
  ★​To access the class members follow the below syntax.
  ★​We are outside the class, we cannot access the instance variables and the
     methods
  ★​directly. We must use object name and dot operator as shown below

Syntax: objectname.variablename = value;
      objectname.methodname(parameter-list);

Where,
object name = object.
variable name = name of the instance variable.
value = value for that.
method name = method which I want to call.
parameter-list = actual values.

Example:
public static void main (String [] args)
{
int area1,area2;
Rectangle rect1 =new Rectangle(); //creating object1
Rectangle rect2 =new Rectangle(); //creating object2
rect1.lenth =15; //accessing variable.
rect1.width =10; //accessing variable.
area1 =rect1.length*rect1.width;
rect2.getData (20, 12); //accessing variable.
area2 =rect2.rectArea();
}
rect1.length =15;
rect1.width =10;
rect2.length =20;
rect2.width =12;

Brunda P, Don Bosco, Chitradurga​ ​    ​     ​      ​     ​      ​      ​   3
```

## Page 4

```text
JAVA PROGRAMMING

Two objects rect1 and rect2 store different values as shown below.

rect1 rect2
rect1.length 15 rect2.length 20
rect1.width 10 rect2.width 12

// Example Implementation of Class and Objects
class Rectangle // Class declaration
{
int length, width; // field declaration (instance variable)
void getData(int x, int y) //Method1 declaration
{
length =x;
width =y;
}
int rectArea() //Method2 declaration
{
int area =length*width;
return (area);
}
}
Class rectArea
{
public static void main(String area [ ])
{
int area1, area2;
Rectangle rect1 =new Rectangle (); // creating objects1
Rectangle rect2=new Rectangle (); // creating objects2
rect1.length =15; // Accessing variable for Object1
rect1.width =10; // Accessing variable for Object1
area1=rect1.length*rect1.width;
rect2 .getData(20,12); // Accessing method for Object2
area2=rect2.rectArea(); // Accessing method for Object2
system.out.println(“Area1=”+area1);
System.out.println(“ Area2=”+ area2);
}
}
Output:
Area1=150
Area2=240

Brunda P, Don Bosco, Chitradurga​ ​     ​     ​      ​        ​   ​   ​   4
```

## Page 5

```text
JAVA PROGRAMMING

        2.​ What are java constructors?
        ●​ Java constructors are special types of methods that are used to initialize an
            object when it is created. It has the same name as its class and is
            syntactically similar to a method. However, constructors have no explicit
            return type.
        ●​ The name of the constructors must be the same as the class name.
        ●​ Java constructors do not have a return type. Even do not use void as a return
            type.
        ●​ There can be multiple constructors in the same class, this concept is known
            as constructor overloading.
        ●​ The access modifiers can be used with the constructors, use if you want to
            change the visibility/accessibility of constructors.
        ●​ Java provides a default constructor that is invoked during the time of object
            creation. If you create any type of constructor, the default constructor
            (provided by Java) is not invoked.

Syntax
Following is the syntax of a constructor −

class ClassName {

    ClassName() {

    }

}

(write constructor program)

        3.​ Explain types of constructors.

There are three different types of constructors in Java, we have listed them as
follows:

        ❖​Default Constructor
        ❖​No-Args Constructor
        ❖​Parameterized Constructor

Brunda P, Don Bosco, Chitradurga​ ​          ​   ​      ​     ​     ​      ​     5
```

## Page 6

```text
JAVA PROGRAMMING

1. Default Constructor
If you do not create any constructor in the class, Java provides a default constructor
that initializes the object.

Example: Default Constructor (A Class Without Any Constructor)
In this example, there is no constructor defined by us. The default constructor is
there to initialize the object.

2. No-Args (No Argument) Constructor
As the name specifies, the No-argument constructor does not accept any argument.
By using the No-Args constructor you can initialize the class data members and
perform various activities that you want on object creation.

Example: No-Args Constructor
This example creates a no-args constructor.

public class Main {
 int num1;
 int num2;

 // Creating no-args constructor
 Main() {
   num1 = -1;
   num2 = -1;
 }

3. Parameterized Constructor
A constructor with one or more arguments is called a parameterized constructor.

Example 1: Parameterized Constructor
This example creates a parameterized constructor.

public class Main {

Brunda P, Don Bosco, Chitradurga​ ​    ​      ​     ​      ​      ​     ​      6
```

**Figure(s) on this page:** Java Constructors: 1 Default Constructor, 2 No-Args Constructor, 3 Parameterized Constructor.

## Page 7

```text
JAVA PROGRAMMING

    int num1;

    int num2;

    // Creating parameterized constructor

    Main(int a, int b) {

        num1 = a;

        num2 = b;

    }

        4.​ What is finalizer in java?

Finalize method in Java is an Object Class method that is used to perform cleanup
activity before destroying any object. The garbage collector calls it before
destroying the object from memory. Finalize() method is called by default for
every object before its deletion.This method helps Garbage Collector to close all
the resources used by the object and helps

JVM in-memory optimization.

public class Demo

{

public static void main(String[] args)

{

String s1 = "Hello World!";

s1 = null;

System.gc();

System.out.println("Garbage collector is called");

}

@Override

protected void finalize()

Brunda P, Don Bosco, Chitradurga​ ​      ​   ​       ​   ​    ​     ​     7
```

## Page 8

```text
JAVA PROGRAMMING

{

System.out.println("Finalize method is called.");

}

}

Garbage Collector

The garbage collector is a part of Java Virtual Machine(JVM). Garbage
collector checks the heap memory, where all the objects are stored by JVM,
looking for unreferenced objects that are no longer needed. And automatically
destroys those objects.

Garbage collector calls finalize() method for clean up activity before
destroying the object. Java does garbage collection automatically; there is no
need to do it explicitly, unlike other programming languages. The garbage
collector in java can be called explicitly using the following method:

System.gc();

System.gc() is a method in java that invokes a garbage collector which will
destroy the unreferenced objects. System.gc() calls finalize() method only once
for each object.

What is the Cleanup Activity?

Cleanup activity is the process of closing all the resources being used by an
object before it is destroyed. Resources that are being used by any object are
database connections, network connections, etc. These resources are released
and clean-up activity is performed by the garbage collector in java and then
the object is deleted.

The major advantage of performing clean-up before garbage collection is data
resources or network connections that are linked to unreferenced objects are
revoked and can be used again. Cleanup ensures resources are not linked to
objects unnecessary and helps JVM in boosting memory optimization and
speed.

    5.​ What is visibility/Access modifier in java?

Brunda P, Don Bosco, Chitradurga​ ​     ​     ​       ​   ​   ​   ​      8
```

## Page 9

```text
JAVA PROGRAMMING

There are two types of modifiers in Java: access modifiers and non-access
modifiers. The access modifiers in Java specify the accessibility or scope of a field,
method, constructor, or class.

There are four types of Java access modifiers:

1. Default

2. Private

3. Protected

4. Public

When we don't use any keyword explicitly, Java will set a default access to a given
class, method or property. The default access modifier is also called
package-private, which means that all members are visible within the same
package but aren't accessible from other packages:

Private:

Any method, property or constructor with the private keyword is accessible from
the same class only. This is the most restrictive access modifier and is core to the
concept of encapsulation. All data will be hidden from the outside world. Private
signifies “just visible inside the enclosing class“.

Protected:

If we declare a method, property or constructor with the protected keyword, we can
access the member from the same package (as with package-private access level)
and in addition from all subclasses of its class, even if they lie in other packages.
Protected signifies “just noticeable inside the enclosing class and any subclasses“.

Public:

If we add the public keyword to a class, method or property then we're making it
available to the whole world, i.e. all other classes in all packages will be able to use
it. This is the least restrictive access modifier.

   6.​ What is FINAL in java?

Brunda P, Don Bosco, Chitradurga​ ​     ​      ​      ​     ​      ​      ​      9
```

## Page 10

```text
JAVA PROGRAMMING

The final keyword in Java is a non-access modifier used to prevent modification. It
can be applied to variables (value cannot change), methods (cannot be overridden)
and classes (cannot be extended).
The following are different contexts where the final is used:
      1.​ Variable
      2.​ Method
      3.​ Class

Characteristics of final keyword in Java

In Java, the final keyword is used to indicate that a variable, method or class
cannot be modified or extended. Here are some of its characteristics:
      ●​ Final variables: Declaring a variable as final prevents its value from
         being changed after initialization, useful for constants.
      ●​ Final methods: When a method is declared as final, it cannot be
         overridden by a subclass. This is useful for methods that are part of a
         class's public API and should not be modified by subclasses.
      ●​ Final classes: When a class is declared as final, it cannot be extended by
         a subclass. This is useful for classes that are intended to be used as is and
         should not be modified or extended.
      ●​ Initialization: Final variables must be initialized either at the time of
         declaration or in the constructor of the class. This ensures that the value
         of the variable is set and cannot be changed.
      ●​ Performance: The use of a final can sometimes improve performance, as
         the compiler can optimize the code more effectively when it knows that a
         variable or method cannot be changed.
      ●​ Security: The final can help improve security by preventing malicious
         code from modifying sensitive data or behavior.

Brunda P, Don Bosco, Chitradurga​ ​    ​     ​      ​      ​     ​      ​      10
```

**Figure(s) on this page:** Final Variable → to create constant variable; Final Methods → prevent method overriding; Final Classes → prevent inheritance.

## Page 11

```text
JAVA PROGRAMMING

Java Final Variable

When a variable is declared with the final keyword, its value can't be changed,
essentially, a constant. This also means that you must initialize a final variable..
Example:
public class Cal {
  public static void main(String[] args) {

        // Define a constant variable PI
        final double PI = 3.14159;
​
        // Print the value of PI
        System.out.println("Value of PI: " + PI);
    }
}
Output
Value of PI: 3.14159

Different Methods of Using Final Variable
Let's see different methods that we can use in Java.
1. final Variable
Example:
// Final variable​
final int THRESHOLD = 5;

2. Blank final Variable
Example:
// Blank final variable​
final int THRESHOLD;

3. Static final Variable
Example:
// Final static variable PI​
static final double PI = 3.141592653589793;

Brunda P, Don Bosco, Chitradurga​ ​        ​        ​   ​   ​   ​      ​     11
```

## Page 12

```text
JAVA PROGRAMMING

4. Static Blank final Variable
Example:
// Blank final static variable​
static final double PI;

Initializing a final Variable

A final variable in Java must be initialized exactly once. If not initialized at the
time of declaration, it is known as a blank final variable. There are three ways to
initialize a final variable:
       ●​ At declaration: the most common approach.
       ●​ In a constructor or instance initializer block: required for blank final
          instance variables. If multiple constructors exist, all must initialize the
          variable.
       ●​ In a static block: used for blank final static variables.

Let us see these two different ways of initializing a final variable
Example:
class Geeks {

    // a final variable direct initialize

  final int THRESHOLD = 5;

     // a blank final variable

  final int CAPACITY;

     // another blank final variable

  final int MINIMUM;

     // a final static variable PI direct initialize

  static final double PI = 3.141592653589793;

Brunda P, Don Bosco, Chitradurga​ ​         ​     ​    ​    ​      ​    ​     12
```

## Page 13

```text
JAVA PROGRAMMING

        // a blank final static variable

    static final double EULERCONSTANT;

        // instance initializer block for initializing CAPACITY

    {

        CAPACITY = 25;

    }

    // static initializer block for initializing EULERCONSTANT

    static{

        EULERCONSTANT = 2.3;

    }

        // constructor for initializing MINIMUM

    public gig()

    {

        MINIMUM = -1;

    }

}

As we all know a final variable cannot be re-assign. But in the case of a reference
final variable, the internal state of the object pointed by that reference variable can
be changed. Note that this is not re-assigning. This property of the final is called
non-transitivity.

Brunda P, Don Bosco, Chitradurga​ ​        ​    ​     ​      ​    ​      ​      13
```

## Page 14

```text
JAVA PROGRAMMING

You can use the final keyword with the variables, classes, and methods in special
situations to restrict some things. We discussed how to use a normal variable and
reference variable with a final keyword.

We also learned how we can restrict a class from overriding a method. A class can
also be made final which ensures that no other class can extend it. This was all
about the final keyword in Java.

7. Explain different contexts where the final is used.

The final keyword is used to define a constant and to make attributes, methods,
and classes final i.e., non-changeable. Methods and classes which are defined as
final cannot be inherited and overridden. The final keyword is a non-access
modifier.

The final keyword can be used with the following topics:

     ​   Variables
     ​   Methods
     ​   Classes

Final Variable
A final variable can be explicitly initialized only once. A reference variable
declared final can never be reassigned to refer to a different object.

With variables, the final modifier often is used with static to make the constant a
class variable.

public class Tester{
  final int value = 10;​

    public void changeValue() {
       value = 14;
    }
    public static void main(String[] args) {
       Tester tester = new Tester();
       tester.changeValue();
    }​
}

Brunda P, Don Bosco, Chitradurga​ ​      ​     ​   ​       ​   ​      ​     14
```

## Page 15

```text
JAVA PROGRAMMING

Tester.java:6: error: cannot assign a value to final variable value
          value = 14;
          ^
1 error

Final Method
A final method cannot be overridden by any subclasses. As mentioned previously,
the final modifier prevents a method from being modified in a subclass.

class FinalTester {
  int value = 10;​

    public final void changeValue() {
      value = 12;
    }
}

public class Tester extends FinalTester {
  public void changeValue() {
    value = 14;
  }
  public static void main(String[] args) {
    Tester tester = new Tester();
    tester.changeValue();
  }
}

Output
       Tester.java:11: error: changeValue() in Tester cannot override changeValue()
       in FinalTester
            public void changeValue() {
                    ^
        overridden method is final
1 error

Final Class

Brunda P, Don Bosco, Chitradurga​ ​     ​      ​     ​      ​         ​   ​   15
```

## Page 16

```text
JAVA PROGRAMMING

The main purpose of using a class being declared as final is to prevent the class
from being subclassed. If a class is marked as final then no class can inherit any
feature from the final class.

Example of Final Class
final class FinalTester {
  int value = 10;​

    public void changeValue() {
      value = 12;
    }
}

public class Tester extends FinalTester {
  public void changeValue() {
    value = 14;
  }
  public static void main(String[] args) {
    Tester tester = new Tester();
    tester.changeValue();
  }
}
Tester.java:10: error: cannot inherit from final FinalTester
public class Tester extends FinalTester {
                   ^
1 error

8. When to use final
The final keyword can be used with variables, methods, and classes to make them
constant so that their value or properties cannot be changed. The final keyword can
be used for the following context:

     ​   To define a final variable so that its value should not be changed.
     ​   To define a final method so that it should not be overridden.
     ​   To define a final class so that it should not be inherited.

9. Differentiate between final, finalize, finally in java.

Brunda P, Don Bosco, Chitradurga​ ​       ​     ​      ​       ​    ​      ​   16
```

## Page 17

```text
JAVA PROGRAMMING

10. Difference between abstraction classes and interfaces.

Brunda P, Don Bosco, Chitradurga​ ​   ​      ​     ​         ​   ​   ​   17
```

**Figure(s) on this page:** Table, final vs finally vs finalize():
| Feature | final | finally | finalize() |
|---|---|---|---|
| Type | Keyword | Code block | Method |
| Used for | Restricting variables, methods, or classes | Exception handling cleanup | Cleanup before garbage collection |
| Location | Used with variables, methods, or class declaration | After try-catch block | Inside class body |
| Modifiability | Prevents modification or extension | Executes regardless of exception | Can be overridden (deprecated as of Java 9) |
| Execution time | Compile-time restriction | Runtime, always after try-catch | Runtime, called by GC before object destruction |
| Examples | `final int x = 10;`, `final class A {}` | `try {} catch {} finally {}` | `protected void finalize() {}` |
| Deprecation | Still active and widely used | Still valid | Deprecated since Java 9 and removed in Java 18 |

## Page 18

```text
JAVA PROGRAMMING

10. Abstract classes and methods in java.
    Data abstraction is the process of hiding certain details and showing only
essential information to the user.​
Abstraction can be achieved with either abstract classes or interfaces.

The abstract keyword is a non-access modifier, used for classes and methods:

   ●​ Abstract class: is a restricted class that cannot be used to create objects (to
      access it, it must be inherited from another class).
   ●​ ​
      Abstract method: can only be used in an abstract class, and it does not have a
      body. The body is provided by the subclass (inherited from).

An abstract class can have both abstract and regular methods:

Brunda P, Don Bosco, Chitradurga​ ​    ​     ​      ​     ​      ​     ​         18
```

**Figure(s) on this page:** Table, Abstract class vs Interface:
| Abstract class | Interface |
|---|---|
| 1) Abstract class can have abstract and non-abstract methods. | Interface can have only abstract methods. Since Java 8, it can have default and static methods also. |
| 2) Abstract class doesn't support multiple inheritance. | Interface supports multiple inheritance. |
| 3) Abstract class can have final, non-final, static and non-static variables. | Interface has only static and final variables. |
| 4) Abstract class can provide the implementation of interface. | Interface can't provide the implementation of abstract class. |
| 5) The abstract keyword is used to declare abstract class. | The interface keyword is used to declare interface. |
| 6) An abstract class can extend another Java class and implement multiple Java interfaces. | An interface can extend another Java interface only. |
| 7) An abstract class can be extended using keyword "extends". | An interface can be implemented using keyword "implements". |
| 8) A Java abstract class can have class members like private, protected, etc. | Members of a Java interface are public by default. |
| 9) Example: `public abstract class Shape{ public abstract void draw(); }` | Example: `public interface Drawable{ void draw(); }` |

## Page 19

```text
  JAVA PROGRAMMING

  abstract class Animal {

      public abstract void animalSound();

      public void sleep() {

          System.out.println("Zzz");

      }

  }

  From the example above, it is not possible to create an object of the Animal class:

  Animal myObj = new Animal(); // will generate an error

  To access the abstract class, it must be inherited from another class. Let's convert
  the Animal class we used in the Polymorphism chapter to an abstract class:

  11. Explains strings in java?
     trings are used for storing text.

  A String variable contains a collection of characters surrounded by double quotes:

Example

Create a variable of type String and assign it a value:

String greeting = "Hello";

  String Length

  A String in Java is actually an object, which means it contains methods that can
  perform certain operations on strings.

  For example, you can find the length of a string with the length() method:

  Brunda P, Don Bosco, Chitradurga​ ​       ​    ​        ​   ​    ​     ​      19
```

## Page 20

```text
  JAVA PROGRAMMING

Example

  String txt = "ABCDEFGHIJKLMNOPQRSTUVWXYZ";
  System.out.println("The length of the txt string is: " + txt.length());

  More String Methods

  There are many string methods available in Java.

  For example:

     ●​ The toUpperCase() method converts a string to upper case letters.
     ●​ The toLowerCase() method converts a string to lower case letters.

Example

  String txt = "Hello World";
  System.out.println(txt.toUpperCase()); // Outputs "HELLO WORLD"

System.out.println(txt.toLowerCase()); // Outputs "hello world"

  Finding a Character in a String

  The indexOf() method returns the index (the position) of the first occurrence of a
  specified text in a string (including whitespace):

Example

  String txt = "Please locate where 'locate' occurs!";

System.out.println(txt.indexOf("locate")); // Outputs 7

  Brunda P, Don Bosco, Chitradurga​ ​     ​      ​       ​     ​      ​     ​   20
```

## Page 21

```text
    JAVA PROGRAMMING

java counts positions from zero.​
0 is the first position in a string, 1 is the second, 2 is the third ...

    You can use the charAt() method to access a character at a specific position in a
    string:

    String txt = "Hello";
    System.out.println(txt.charAt(0)); // H

    System.out.println(txt.charAt(4)); // o

    Comparing Strings

    To compare two strings, you can use the equals() method:

 Example

    String txt1 = "Hello";

    String txt2 = "Hello";

    String txt3 = "Greetings";

    String txt4 = "Great things";

    System.out.println(txt1.equals(txt2)); // true

    System.out.println(txt3.equals(txt4)); // false

    Removing Whitespace

    The trim() method removes whitespace from the beginning and the end of a string:

 Example

    String txt = " Hello World ";
    System.out.println("Before: [" + txt + "]");
    System.out.println("After: [" + txt.trim() + "]");

    Brunda P, Don Bosco, Chitradurga​ ​         ​      ​       ​      ​    ​   ​   21
```

## Page 22

```text
JAVA PROGRAMMING

12. Explain static class in java?
    Static classes in Java are allowed only for inner classes which are defined under
some other class, as static outer class is not allowed which means that we can't use
static keyword with outer class.
       Static classes are defined the same as other inner classes in Java only with a
static keyword in front of its name. These classes have some unique characteristics
that make them differ from other non-static inner classes.

Features of Java Static Classes
The following are the features of static classes in Java:

   ​   Static classes do not need to create an instance of outer containing class in
       order to create its own instance.
          ○​ A static class can access members(variables/methods) of outer
              containing class only if they are static in nature.Which means that a
              static nested class does not have access to the instance variables and
              methods of the outer class.

Syntax of Java Static Class
The syntax of static nested class is as follows −

class MyOuter {
  static class Nested_Demo {
  }
}

Instantiating a static nested class is a bit different from instantiating an inner class.
The following programs show how to use a static nested class in multiple cases.

Example of Java Static Class
In this example, we've created a class Outer and an inner static class as
NestedDemo within it. In the main() method, we're using the static method of static
class directly without any reference as main is part of Outer class.

public class Outer {
  static class NestedDemo {
    public static void print() {
      System.out.println("This is my nested class");

Brunda P, Don Bosco, Chitradurga​ ​      ​     ​      ​      ​      ​      ​      22
```

## Page 23

```text
JAVA PROGRAMMING

        }
    }

    public static void main(String args[]) {
      NestedDemo.print();
    }
}

if you compile and execute the above program, you will get the following result −

Output

This is my nested class

12. Why Are Java Wrapper Classes Required?
Normally, when we work with Numbers, we use primitive data types such as byte,
int, long, double, etc.

Example
int i = 5000;
float gpa = 13.65f;
double mask = 125;
   ​ Wrapper classes are those whose objects wrap a primitive data type within
       them.
   ​ In the java.lang package java provides a separate class for each of the
       primitive data types namely Byte, Character, Double, Integer, Float,
       Long, Short.
   ​ At the time of instantiation, these classes accept a primitive datatype
       directly, or in the form of String.
   ​ Wrapper classes provide methods to convert primitive datatypes within them
       to String objects and, to compare them with other objects etc.
   ​ Using wrapper classes, you can also add primitive datatypes to various
       Collection objects such as ArrayList, HashMap etc. You can also pass
       primitive values over a network using wrapper classes.

All the wrapper classes (Integer, Long, Byte, Double, Float, Short) are subclasses
of the abstract class Number.

Brunda P, Don Bosco, Chitradurga​ ​      ​     ​   ​     ​     ​     ​      23
```

## Page 24

```text
JAVA PROGRAMMING

Object of Java Wrapper Class
The object of the wrapper class contains or wraps its respective primitive data type.
Converting primitive data types into objects is called boxing, and this is taken care
of by the compiler. Therefore, while using a wrapper class you just need to pass the
value of the primitive data type to the constructor of the Wrapper class.

And the Wrapper object will be converted back to a primitive data type, and this
process is called unboxing. The Number class is part of the java.lang package.

Creating Java Wrapper Class Objects
In Java, to create a wrapper object, you have to use the wrapper class instead of the
primitive data type.

If you want to print the values of these objects, just print the object.

Consider the below syntax:

Example of Java Wrapper Class
Following is an example of boxing and unboxing −

In this example, we've showcased the use of primitives and their operations using a
wrapper class. In the first statement we've assigned an int to an Integer object x
which is termed as boxing. In the second statement, we're adding 10 to x which
requires x to be unboxed as int and addition is performed and result is assigned
back to the variable x and printed.

public class Test {

  public static void main(String args[]) {
   Integer x = 5; // boxes int to an Integer object

Brunda P, Don Bosco, Chitradurga​ ​      ​     ​      ​      ​      ​      ​   24
```

**Figure(s) on this page:** Wrapper classes: Number at the top, with Byte, Double, Float, Integer, Short, Long under it.

## Page 25

```text
JAVA PROGRAMMING

        x = x + 10; // unboxes the Integer to a int
        System.out.println(x);
    }
}

Output
15
When x is assigned an integer value, the compiler boxes the integer because x is an
integer object. Later, x is unboxed so that they can be added as an integer.

List of Java Wrapper Classes
Following is the list of the wrapper classes that all the subclasses of the Number
class −

    Sr.No     Class & Description

    1         Boolean
              The Java Boolean class wraps a value of the primitive type
              boolean in an object.

    2         Byte
              The Java Byte class wraps a value of the primitive type byte in an
              object.

    3         Character
              The Java Character class wraps a value of the primitive type char
              in an object.

    4         Double
              The Java Double class wraps a value of the primitive type double
              in an object.

    5         Float
              The Java Float class wraps a value of the primitive type float in an
              object.

    6         Integer
              The Java Float class wraps a value of the primitive type float in an
              object.

Brunda P, Don Bosco, Chitradurga​ ​       ​      ​     ​      ​     ​      ​     25
```

## Page 26

```text
JAVA PROGRAMMING

 7          Long
            The Java Long class wraps a value of the primitive type long in an
            object.

 8          Short
            The Java Short class wraps a value of the primitive type short in an
            object.

13. Write a note on i. This ii. Super
 i. The “this” keyword refers to the current object in a method or constructor.

The most common use of “this” keyword is to eliminate the confusion between
class attributes and parameters with the same name (because a class attribute is
shadowed by a method or constructor parameter). If you omit the keyword in the
example above, the output would be "0" instead of "5".

this can also be used to:

     ●​ Invoke current class constructor
     ●​ Invoke current class method
     ●​ Return the current class object
     ●​ Pass an argument in the method call
     ●​ Pass an argument in the constructor call

Example:
public class Main {
 int x;

 // Constructor with a parameter
 public Main(int x) {
   this.x = x;
 }

 // Call the constructor
 public static void main(String[] args) {
   Main myObj = new Main(5);

Brunda P, Don Bosco, Chitradurga​ ​     ​      ​     ​      ​     ​      ​        26
```

## Page 27

```text
JAVA PROGRAMMING

        System.out.println("Value of x = " + myObj.x);
    }
}

ii. Super:
    Definition and Usage

The super keyword refers to superclass (parent) objects.

It is used to call superclass methods, and to access the superclass constructor.

The most common use of the super keyword is to eliminate the confusion between
superclasses and subclasses that have methods with the same name.To understand
the super keyword, you should have a basic understanding of Inheritance and
Polymorphism

class Animal { // Superclass (parent)
  public void animalSound() {
    System.out.println("The animal makes a sound");
  }
}

class Dog extends Animal { // Subclass (child)
  public void animalSound() {
    super.animalSound(); // Call the superclass method
    System.out.println("The dog says: bow wow");
  }
}

public class Main {
  public static void main(String args[]) {
    Animal myDog = new Dog(); // Create a Dog object
    myDog.animalSound(); // Call the method on the Dog object
  }
}

14. What are java variables.?Explain its types.

Variables are containers for storing data values.

Brunda P, Don Bosco, Chitradurga​ ​        ​     ​       ​   ​    ​      ​     27
```

## Page 28

```text
JAVA PROGRAMMING

In Java, there are different types of variables, for example:

   ●​ String - stores text, such as "Hello". String values are surrounded by double
      quotes
   ●​ int - stores integers (whole numbers), without decimals, such as 123 or -123
   ●​ float - stores floating point numbers, with decimals, such as 19.99 or -19.99
   ●​ char - stores single characters, such as 'a' or 'B'. Char values are surrounded
      by single quotes
   ●​ boolean - stores values with two states: true or false

Declaring (Creating) Variables

To create a variable in Java, you need to:

   ●​ Choose a type (like int or String)
   ●​ Give the variable a name (like x, age, or name)
   ●​ Optionally assign it a value using =

Java Variables Types
The following are the three types of Java variables:

   ​   Local variables
   ​   Instance variables
   ​   Class/Static variables

1. Java Local Variables
    ➢​Local variables are declared in methods, constructors, or blocks.
    ➢​Local variables are created when the method, constructor or block is entered
       and the variable will be destroyed once it exits the method, constructor, or
       block.
    ➢​Access modifiers cannot be used for local variables.
    ➢​Local variables are visible only within the declared method, constructor, or
       block.
    ➢​Local variables are implemented at stack level internally.
    ➢​There is no default value for local variables, so local variables should be
       declared and an initial value should be assigned before the first use.

Example 1: Variable's local scope with initialization

Brunda P, Don Bosco, Chitradurga​ ​     ​     ​        ​    ​     ​     ​      28
```

## Page 29

```text
JAVA PROGRAMMING

Here, age is a local variable. This is defined inside pupAge() method and its scope
is limited to only this method.

public class Test {
  public void pupAge() {
    int age = 0;
    age = age + 7;
    System.out.println("Puppy age is : " + age);
  }
  public static void main(String args[]) {
    Test test = new Test();
    test.pupAge();
  }
}
Output

Puppy age is: 7

Example 2: Variable's local scope without initialization
Following example uses age without initializing it, so it would give an error at the
time of compilation.

public class Test {
  public void pupAge() {
    int age;
    age = age + 7;
    System.out.println("Puppy age is : " + age);
  }

    public static void main(String args[]) {
      Test test = new Test();
      test.pupAge();
    }
}

Brunda P, Don Bosco, Chitradurga​ ​      ​     ​   ​      ​     ​      ​     29
```

## Page 30

```text
JAVA PROGRAMMING

Output

Test.java:4:variable number might not have been initialized
age = age + 7;
      ^
1 error

2. Java Instance Variables
    ➢​Instance variables are declared in a class, but outside a method, constructor
       or any block.
    ➢​When a space is allocated for an object in the heap, a slot for each instance
       variable value is created.
    ➢​Instance variables are created when an object is created with the use of the
       keyword 'new' and destroyed when the object is destroyed.
    ➢​Instance variables hold values that must be referenced by more than one
       method, constructor or block, or essential parts of an object's state that must
       be present throughout the class.
    ➢​Instance variables can be declared in class level before or after use.
    ➢​Access modifiers can be given for instance variables.
    ➢​The instance variables are visible for all methods, constructors and block in
       the class. Normally, it is recommended to make these variables private
       (access level). However, visibility for subclasses can be given for these
       variables with the use of access modifiers.
    ➢​Instance variables have default values. For numbers, the default value is 0,
       for Booleans it is false, and for object references it is null. Values can be
       assigned during the declaration or within the constructor.
    ➢​Instance variables can be accessed directly by calling the variable name
       inside the class. However, within static methods (when instance variables are
       given accessibility), they should be called using the fully qualified name.
       ObjectReference.VariableName.

Example of Java Instance Variables
import java.io.*;

public class Employee {

Brunda P, Don Bosco, Chitradurga​ ​    ​      ​     ​      ​      ​     ​      30
```

## Page 31

```text
JAVA PROGRAMMING

  // this instance variable is visible for any child class.
  public String name;

  // salary variable is visible in Employee class only.
  private double salary;

  // The name variable is assigned in the constructor.
  public Employee (String empName) {
     name = empName;
  }

  // The salary variable is assigned a value.
  public void setSalary(double empSal) {
     salary = empSal;
  }

  // This method prints the employee details.
  public void printEmp() {
     System.out.println("name : " + name );
     System.out.println("salary :" + salary);
  }

  public static void main(String args[]) {
    Employee empOne = new Employee("Ransika");
    empOne.setSalary(1000);
    empOne.printEmp();
  }
}
Output

name : Ransika
salary :1000.0

Brunda P, Don Bosco, Chitradurga​ ​       ​      ​      ​     ​   ​   ​   31
```

## Page 32

```text
JAVA PROGRAMMING

3. Java Class/Static Variables
    ➢​Class variables also known as static variables are declared with the static
       keyword in a class, but outside a method, constructor or a block.
    ➢​There would only be one copy of each class variable per class, regardless of
       how many objects are created from it.
    ➢​Static variables are rarely used other than being declared as constants.
       Constants are variables that are declared as public/private, final, and static.
       Constant variables never change from their initial value.
    ➢​Static variables are stored in the static memory. It is rare to use static
       variables other than declared final and used as either public or private
       constants.
    ➢​Static variables are created when the program starts and destroyed when the
       program stops.
    ➢​Visibility is similar to instance variables. However, most static variables are
       declared public since they must be available for users of the class.
    ➢​Default values are same as instance variables. For numbers, the default value
       is 0; for Booleans, it is false; and for object references, it is null. Values can
       be assigned during the declaration or within the constructor. Additionally,
       values can be assigned in special static initializer blocks.
    ➢​Static variables can be accessed by calling with the class name
       ClassName.VariableName.
    ➢​When declaring class variables as public static final, then variable names
       (constants) are all in upper case. If the static variables are not public and
       final, the naming syntax is the same as instance and local variables.

Example of Java Class/Static Variables
import java.io.*;

public class Employee {

  // salary variable is a private static variable
  private static double salary;

  // DEPARTMENT is a constant
  public static final String DEPARTMENT = "Development ";

Brunda P, Don Bosco, Chitradurga​ ​      ​      ​     ​      ​      ​      ​      32
```

## Page 33

```text
JAVA PROGRAMMING

    public static void main(String args[]) {
      salary = 1000;
      System.out.println(DEPARTMENT + "average salary:" + salary);
    }
}

Output

Development average salary:1000

15. What is method overloading?
    In Java, Method Overloading allows a class to have multiple methods with the
same name but different parameters, enabling compile-time (static) polymorphism.
      ●​ Methods can share the same name if their parameter lists differ.
      ●​ Cannot overload by return type alone; parameters must differ.
      ●​ The compiler chooses the most specific match when multiple methods
         could apply.

note:Write lab program
16 . What is method overriding?
        When a subclass provides a specific implementation for a method that is
already defined in its parent class, it is called method overriding. The overridden
method in the subclass must have the same name, parameters, and return type as
the method in the parent class.

Rules for Method Overriding

        ●​ Name, parameters, and return type must match the parent method.
        ●​ Java picks which method to run at run time, based on the actual object
           type, not just the reference variable type.
        ●​ Static methods cannot be overridden.

Note: write lab program
17. List out difference between overloading and overriding.

Brunda P, Don Bosco, Chitradurga​ ​    ​      ​     ​      ​     ​     ​      33
```

## Page 34

```text
JAVA PROGRAMMING

Brunda P, Don Bosco, Chitradurga​ ​   ​   ​   ​   ​   ​   ​   34
```

**Figure(s) on this page:** Table, Method Overloading vs Method Overriding:
| Method Overloading | Method Overriding |
|---|---|
| Method overloading is performed within class. | Method overriding occurs in two classes that have IS-A (inheritance) relationship. |
| In case of method overloading, parameter must be different. | In case of method overriding, parameter must be same. |
| Method overloading is the example of compile time polymorphism. | Method overriding is the example of run time polymorphism. |
| Method overloading is used to increase the readability of the program. | Method overriding is used to provide the specific implementation of the method that is already provided by its super class. |
| Access specifier can be changed. | Access specifier must not be more restrictive than original method (can be less restrictive). |
| Static methods can be overloaded, which means a class can have more than one static method of same name. | Static methods cannot be overridden; even if you declare a same static method in child class it has nothing to do with the same method of parent class. |
| private and final methods can be overloaded. | private and final methods cannot be overridden. |
| Return type of method does not matter in case of method overloading; it can be same or different. | Return type must be same or covariant in method overriding. |
| Overloading is a compile-time concept. | Overriding is a run-time concept. |

