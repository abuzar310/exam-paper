# UNIT I: OOP CONCEPTS AND JAVA FUNDAMENTALS – 5 MARKS

## Q1. Define object-oriented programming. Explain any five basic concepts of OOP.

**Object-oriented programming** is an approach that modularizes programs by creating a partitioned memory area for both functions and data that can be used as templates for creating copies of such modules on demand.

1. **Class:** A blueprint or template that defines the data and methods of its objects, e.g. `class Student { }`.
2. **Object:** An instance of a class that represents a real entity; Object = Method + Data.
3. **Encapsulation:** Wrapping data and methods into a single unit (class) and hiding the data from the outside world.
4. **Inheritance:** Creating a new class from an existing class with `extends`, so its properties and methods are reused.
5. **Polymorphism:** One name, many forms: compile-time (method overloading) and run-time (method overriding).

## Q2. List the benefits and applications of OOP.

### Benefits

1. **Reusability:** Through inheritance we can eliminate redundant code and extend the use of existing classes.
2. **Security:** Data hiding helps the programmer build secure programs that cannot be invaded by code in other parts of the program.
3. **Easy maintenance:** Work is easily divided by objects, systems can be upgraded from small to large, and software complexity is easily managed.

### Applications

4. **Systems:** Real-time systems, client-server systems, office automation systems and object-oriented databases.
5. **Special areas:** AI and expert systems, simulation and modelling, neural networks and parallel programming, hypertext and hypermedia, and CIM/CAD/CAM systems.

## Q3. What is the JVM? Explain its role in executing a Java program.

1. **Meaning:** JVM (Java Virtual Machine) is the runtime environment that executes Java bytecode.
2. **Bytecode:** The Java compiler (`javac`) converts the `.java` source file into bytecode stored in a `.class` file.
3. **Loading and checking:** The JVM loads the class, verifies the bytecode and manages memory.
4. **Execution:** It runs the bytecode using an interpreter and the JIT (Just-In-Time) compiler, and frees unused objects by garbage collection.
5. **Platform independence:** Each OS (Windows, Linux, Mac) has its own JVM, so the same bytecode runs anywhere: .java → javac → .class → JVM → output.

## Q4. Explain any five important features of Java.

1. **Simple and small:** Java leaves out confusing C/C++ features such as pointers, preprocessor header files, goto statements and operator overloading.
2. **Compiled and interpreted:** The compiler turns source code into bytecode, and the interpreter turns bytecode into machine code.
3. **Platform-independent and portable:** Bytecode runs on any machine, and data-type sizes are machine-independent, so programs move easily between systems.
4. **Object-oriented:** Java is a true object-oriented language; all code and data live inside objects and classes.
5. **Multithreaded:** Java handles multiple tasks at the same time, so one task need not finish before another begins.

## Q5. Define variables and constants. Explain the different data types in Java with examples.

1. **Variable:** A named memory location whose value can change during the program, e.g. `int age = 20;`.
2. **Constant:** A value that cannot change once set; it is declared with `final`, e.g. `final double PI = 3.14;`.
3. **Integer types:** `byte`, `short`, `int` and `long` store whole numbers, e.g. `int n = 10;`.
4. **Other primitive types:** `float` and `double` store decimals, `char` one character and `boolean` true/false, e.g. `char grade = 'A';`.
5. **Non-primitive types:** String, arrays, classes and interfaces refer to objects, e.g. `String name = "Ravi";`.

## Q6. What are operators and expressions? Explain the major categories of Java operators with examples.

An **operator** is a symbol that performs an operation; an **expression** combines values, variables and operators to give a result, e.g. `a + b`.

1. **Arithmetic:** `+ - * / %` do calculations, e.g. `a % b` gives the remainder.
2. **Relational:** `== != > < >= <=` compare two values and give true or false, e.g. `a > b`.
3. **Logical:** `&&` (AND), `||` (OR) and `!` (NOT) join or reverse conditions, e.g. `a > 0 && b > 0`.
4. **Assignment and unary:** `= += -= *=` assign values; `++` and `--` add or subtract 1, e.g. `i++`.
5. **Conditional:** `condition ? value1 : value2`, e.g. `big = (a > b) ? a : b;`.

## Q7. Explain the if, if-else and switch statements with suitable syntax.

1. **if:** Runs its block only when the condition is true: `if (age >= 18) { System.out.println("Adult"); }`.
2. **if-else:** Chooses between two blocks: `if (n % 2 == 0) { ... "Even" } else { ... "Odd" }`.
3. **switch:** Selects the matching case from many choices: `switch (day) { case 1: ...; break; default: ...; }`.
4. **break in switch:** It stops execution from falling into the next case.
5. **default:** It runs when no case matches the value of the expression.

## Q8. Differentiate between branching statements and looping statements in Java.

| Basis | Branching statements | Looping statements |
| --- | --- | --- |
| Meaning | Change or transfer the normal flow of control. | Repeat a block of statements. |
| Statements | `break`, `continue`, `return`. | `for`, `while`, `do-while`. |
| Working | Jump to another point once. | Run the same block again and again. |
| Condition | Act when reached (often inside an if). | Repeat while the condition is true. |
| Use | Exit a loop or switch, skip a turn, leave a method. | Print a series, process an array, add numbers. |

## Q9. Explain while, do-while and for loops with syntax.

1. **while:** Checks the condition first, so it may run zero times: `while (i <= 5) { System.out.println(i); i++; }`.
2. **do-while:** Runs the body first and checks later, so it runs at least once: `do { System.out.println(i); i++; } while (i <= 5);`.
3. **for:** Keeps initialisation, condition and update in one line: `for (int i = 1; i <= 5; i++) { System.out.println(i); }`.
4. **Choice:** `for` is used when the number of repetitions is known; `while` and `do-while` when it depends on a condition.
5. **Infinite loop:** The loop variable must change in every turn, otherwise the loop never stops.

## Q10. How do you declare, initialize and access a one-dimensional array in Java? Give an example.

1. **Array:** A fixed-size sequence of values of the same type under one name.
2. **Declare:** `int[] marks;` or `int marks[];`.
3. **Initialise:** `marks = new int[3];` or directly `int[] marks = {70, 80, 90};`.
4. **Access:** Each element is used by its index, starting from 0: `marks[0]` is 70.
5. **Length:** `marks.length` gives the number of elements and is used in loops.

```java
int[] marks = {70, 80, 90};
for (int i = 0; i < marks.length; i++)
  System.out.println(marks[i]);
```

**Output:** 70, 80, 90 (each on a new line)

## Q11. Differentiate between one-dimensional and two-dimensional arrays.

| Basis | One-dimensional array | Two-dimensional array |
| --- | --- | --- |
| Storage | Values in a single row (a list). | Values in rows and columns (an array of arrays). |
| Index | One index. | Two indices (row, column). |
| Declaration | `int[] a = {10, 20, 30};` | `int[][] m = {{1, 2}, {3, 4}};` |
| Access | `a[i]` | `m[i][j]` |
| Use | A list, e.g. marks of students. | A table or matrix. |

# UNIT II: OBJECTS AND CLASSES – 5 MARKS

## Q1. Define a class and an object. Explain how a class is declared and an object is created in Java.

1. **Class:** A class is the template or blueprint from which objects are created; it is declared with the keyword `class`.
2. **Object:** An object is an instance of a class, with its own copy of the instance variables.
3. **Declaring a class:** `class Student { int age = 20; void show() { System.out.println(age); } }`.
4. **Creating an object:** `Student s = new Student();`, where `new` allocates memory and returns the object's reference.
5. **Using the object:** Members are reached with the dot operator: `s.show();` prints 20.

## Q2. Explain instance variables, methods and access to class members.

1. **Instance variable:** Declared inside a class but outside methods; each object gets its own copy, e.g. `int roll;`.
2. **Method:** A named block of code that performs an action; it has a return type, a name and parameters, e.g. `void display() { }`.
3. **Access:** Members are used through an object and the dot operator: `objectname.variablename` and `objectname.methodname()`.
4. **Access modifiers:** `public`, `private` and `protected` decide which members other classes can reach.
5. **Private members:** They are hidden and are used only through the public methods of the class (data hiding).

## Q3. What is a constructor? Explain default and parameterized constructors with examples.

A **constructor** is a special method used to initialise an object when it is created; it has the same name as the class and no return type.

1. **Called automatically:** It runs by itself when an object is created with `new`.
2. **Default constructor:** If no constructor is written, Java provides a default constructor that initialises the object.
3. **No-args constructor:** Written by the programmer without parameters: `Student() { age = 18; }`.
4. **Parameterised constructor:** Takes values to initialise the object: `Student(int a) { age = a; }`.
5. **Use:** `Student s1 = new Student();` gives age 18 and `Student s2 = new Student(20);` gives age 20.

## Q4. What is the purpose of the finalize() method? State its limitations.

1. **Purpose:** The garbage collector calls `finalize()` before destroying an object, so the object can do its cleanup.
2. **Syntax:** It is a method of the Object class, overridden as `protected void finalize() { }`.
3. **No guarantee:** There is no guarantee when, or even whether, it will run.
4. **Unreliable:** The order is not fixed, it slows garbage collection, and an exception thrown inside it is ignored.
5. **Deprecated:** It is deprecated since Java 9; `close()` and try-with-resources are used for cleanup instead.

## Q5. Differentiate between method overloading and method overriding.

| Basis | Method overloading | Method overriding |
| --- | --- | --- |
| Where | Within the same class. | In two classes with an IS-A (inheritance) relationship. |
| Parameters | Must be different. | Must be the same. |
| Polymorphism | Compile-time polymorphism. | Run-time polymorphism. |
| Purpose | Increases the readability of the program. | Gives a specific implementation of a method already in the superclass. |
| Return type | Can be same or different. | Must be same or covariant. |

## Q6. Explain the use of the final keyword with variables, methods and classes.

1. **final variable:** Its value cannot be changed after initialisation, so it makes a constant: `final double PI = 3.14159;`.
2. **Initialising:** A final variable is given its value once, at declaration or in the constructor; `static final` makes a class constant.
3. **final method:** It cannot be overridden by a subclass.
4. **final class:** It cannot be extended, e.g. `String`; extending it gives "cannot inherit from final".
5. **Benefits:** It protects values and behaviour from change and can help the compiler optimise the code.

## Q7. What is an abstract class? Explain abstract methods with an example.

1. **Abstract class:** A class declared with `abstract`; its objects cannot be created.
2. **Contents:** It can have both abstract methods and normal methods with a body.
3. **Abstract method:** A method declared with `abstract` and no body: `abstract void draw();`.
4. **Subclass:** A subclass that `extends` it must give a body to every abstract method.
5. **Use:** It achieves abstraction; its reference can hold a subclass object.

```java
abstract class Shape {
  abstract void draw();
}
class Circle extends Shape {
  void draw() { System.out.println("Circle"); }
}
// Shape s = new Circle(); s.draw(); prints Circle
```

## Q8. Explain Java visibility controls: public, private, protected and default access.

1. **public:** Available to the whole world: all classes in all packages can use it; the least restrictive.
2. **private:** Accessible only inside the same class; the most restrictive, and the core of encapsulation.
3. **protected:** Accessible in the same package and in all subclasses, even in other packages.
4. **default:** No keyword is written; also called package-private, visible only within the same package.
5. **Purpose:** They control the scope of fields, methods, constructors and classes, and protect data.

## Q9. Differentiate between String and StringBuffer.

| Basis | String | StringBuffer |
| --- | --- | --- |
| Nature | Immutable: contents cannot change. | Mutable: contents can change. |
| Changing text | Creates a new object every time. | Changes the same object. |
| Methods | `length()`, `concat()`, `substring()`. | `append()`, `insert()`, `delete()`, `reverse()`. |
| Speed | Slower when text changes often. | Faster when text changes often. |
| Creation | `String s = "Java";` | `StringBuffer sb = new StringBuffer("Java");` |

## Q10. What is the Vector class? Mention its important features and any four common methods.

1. **Vector:** A growable array class in `java.util`; its size increases as elements are added.
2. **Features:** It stores objects, keeps insertion order, allows duplicates and gives access by index.
3. **Synchronized:** Its methods are synchronized, so it is thread-safe.
4. **add() and get():** `add(e)` adds an element; `get(i)` returns the element at index i.
5. **remove() and size():** `remove(i)` deletes an element; `size()` gives the number of elements.

## Q11. What are wrapper classes? Give examples and explain their purpose.

1. **Meaning:** A wrapper class is a class whose object wraps (holds) a primitive value.
2. **Examples:** byte–Byte, short–Short, int–Integer, long–Long, float–Float, double–Double, char–Character, boolean–Boolean (all in java.lang).
3. **Collections:** Collections such as ArrayList and Vector store only objects, so primitives are stored as wrapper objects.
4. **Conversion:** They give useful methods such as `Integer.parseInt("25")` and `toString()`.
5. **Autoboxing and unboxing:** `Integer x = 10;` turns a primitive into an object automatically; `int y = x;` turns it back.

## Q12. Explain the uses of this and super keywords.

1. **this:** It refers to the current object in a method or constructor.
2. **Uses of this:** It removes confusion between a class attribute and a parameter with the same name (`this.x = x;`), and calls the current class constructor or method.
3. **super:** It refers to the superclass (parent) object.
4. **Uses of super:** It calls superclass methods (`super.show()`) and the superclass constructor (`super()`).
5. **Rule:** `this()` or `super()` must be the first statement in a constructor.

## Q13. Explain static variables, static methods and static nested classes.

1. **Static variable:** It belongs to the class; one copy is shared by all objects, e.g. `static int count;`.
2. **Memory:** A static variable gets memory only once, when the class is loaded.
3. **Static method:** It is called with the class name, without an object, e.g. `Test.show();`; `main()` is static.
4. **Restriction:** A static method cannot directly use instance variables, instance methods, `this` or `super`.
5. **Static nested class:** A class declared `static` inside another class; its object is created without an outer object: `Outer.Inner obj = new Outer.Inner();`.

# UNIT III: INHERITANCE, EXCEPTION HANDLING AND MULTITHREADING – 5 MARKS

## Q1. Define inheritance. Explain single, multilevel and hierarchical inheritance.

**Inheritance** is the process by which one class (subclass) acquires the properties and methods of another class (superclass) using the `extends` keyword.

1. **Terms:** The existing class is the superclass (parent); the new class is the subclass (child).
2. **Single:** One subclass inherits from one superclass (A → B): `class B extends A { }`.
3. **Multilevel:** Inheritance takes place in a chain (A → B → C): C inherits B, which inherits A.
4. **Hierarchical:** Many subclasses inherit from one superclass: B and C both inherit A.
5. **Advantages:** Code reusability and method overriding; Java does not allow multiple inheritance with classes.

## Q2. Why does Java use interfaces to support multiple inheritance of type? Explain briefly.

1. **Problem:** A class cannot extend two classes, because the same method in both parents creates ambiguity (the diamond problem).
2. **Interface:** An interface has abstract methods (only a contract, no body), so two interfaces cannot clash over code.
3. **Many interfaces:** A class can implement several interfaces, separated by commas: `class C implements A, B { }`.
4. **One body:** The class writes the body of each method once, so there is no confusion about which code to run.
5. **Result:** The class gets multiple inheritance of type, and can still extend one class: `class C extends X implements A, B`.

## Q3. Differentiate between an abstract class and an interface.

| Basis | Abstract class | Interface |
| --- | --- | --- |
| Methods | Both abstract and non-abstract methods. | Only abstract methods; since Java 8, default and static methods also. |
| Variables | Final, non-final, static and non-static variables. | Only static and final variables. |
| Multiple inheritance | Not supported. | Supported. |
| Keyword | Declared with `abstract`; used with `extends`. | Declared with `interface`; used with `implements`. |
| Access of members | Can be private, protected, etc. | Public by default. |

## Q4. What is a package? State the advantages of packages and name some Java API packages.

A **package** is a collection of classes, interfaces and sub-packages that are grouped together.

1. **Organisation:** Related classes and interfaces are kept together like folders, so they are easy to find.
2. **No naming conflicts:** Two classes in different packages can have the same name.
3. **Access protection and reuse:** Packages control access and let classes be reused with `import`.
4. **java.lang and java.util:** `java.lang` has the core language classes; `java.util` has utilities such as Scanner, date and time, and random numbers.
5. **java.io, java.net and java.sql:** `java.io` handles input and output, `java.net` networking (sockets, URL) and `java.sql` database access.

## Q5. Explain how to create, compile, import and use a user-defined package.

1. **Create:** Write `package mypack;` as the first statement, then a public class: `public class Test { ... }`.
2. **Save:** Save the file so that the folder name matches the package name (mypack).
3. **Compile:** `javac -d . Test.java` creates the folder mypack with Test.class inside.
4. **Import:** In another program write `import mypack.Test;` (one class) or `import mypack.*;` (whole package), or use the full name `mypack.Test`.
5. **Use and run:** Create an object, `Test t = new Test(); t.show();`, then compile and run the program with `javac Demo.java` and `java Demo`.

## Q6. What is an exception? Explain the Java exception hierarchy briefly.

An **exception** is an unwanted event during program execution that interrupts the normal flow of the program.

1. **Throwable:** All exceptions and errors are subclasses of the Throwable class (under Object).
2. **Error:** Serious problems such as OutOfMemoryError that programs normally do not handle; errors are unchecked.
3. **Exception:** Conditions that a program can catch and handle.
4. **Checked exceptions:** Checked at compile time and must be handled or declared, e.g. IOException, SQLException, ClassNotFoundException.
5. **Unchecked exceptions:** RuntimeException and its subclasses, found at run time, e.g. ArithmeticException, NullPointerException.

```text
Object
  +-- Throwable
        +-- Error (unchecked)
        +-- Exception
              +-- RuntimeException (unchecked)
              +-- IOException, SQLException (checked)
```

## Q7. Explain the purpose of try, catch and finally blocks.

1. **try:** The try block contains the code that might throw an exception.
2. **catch:** The catch block handles the exception if it occurs; one try can have many catch blocks.
3. **finally:** The finally block holds cleanup code and runs whether an exception occurs or not.
4. **When finally does not run:** On `System.exit()`, a JVM crash or an infinite loop before it.
5. **Flow:** An exception in try jumps to the matching catch, then finally runs and the program continues.

```java
class FinallyExample {
  public static void main(String[] args) {
    int[] numbers = {1, 2, 3};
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
```

**Output:**

```text
Exception caught.
Finally block executed.
Program continues...
```

## Q8. Differentiate between throw and throws.

| Basis | throw | throws |
| --- | --- | --- |
| Purpose | Explicitly throws an exception. | Declares the exceptions a method may throw. |
| Position | Written inside a method or block. | Written in the method signature. |
| Number | Throws one exception object at a time. | Can declare many exception types. |
| Followed by | An exception object. | Exception class names. |
| Example | `throw new ArithmeticException();` | `void read() throws IOException` |

## Q9. What is the life cycle of a thread? Name and explain its main states.

The **life cycle of a thread** is the set of states a thread goes through: it is born, started, runs and then dies.

1. **New:** A new thread begins in the new (born) state and stays there until the program calls `start()`.
2. **Runnable:** After `start()`, the thread becomes runnable and is considered to be executing its task.
3. **Waiting:** The thread waits for another thread to perform a task, and returns to runnable only when signalled.
4. **Timed waiting:** The thread waits for a fixed time, e.g. `sleep(1000)`, and returns to runnable when the time ends.
5. **Terminated (dead):** The thread enters this state when it completes its task or otherwise ends.

## Q10. List the advantages and common issues of multithreaded programming.

### Advantages

1. **Performance and responsiveness:** Several tasks run at once, so the CPU is used better and the application stays responsive.
2. **Resource sharing:** Threads share the same memory, and thread-to-thread communication is faster than between processes.

### Issues

3. **Race condition:** Threads change the same data at the same time and give a wrong result.
4. **Deadlock and starvation:** Threads wait for each other forever, or one thread waits too long for a resource.
5. **Complex debugging and overhead:** Testing is difficult, and context switching costs CPU time and memory.

## Q11. Explain two ways to create a thread in Java.

1. **Extending Thread:** Make a subclass of Thread and override `run()` with the code to be executed.
2. **Starting it:** Create its object and call `start()`, which begins the thread and internally calls `run()`.
3. **Implementing Runnable:** Make a class that implements Runnable and define `run()`.
4. **Starting it:** Pass the object to the Thread constructor: `new Thread(new Task()).start();`.
5. **Better way:** Runnable is preferred, because the class can still extend another class.

```java
class MyThread extends Thread {
  public void run() {
    System.out.println("Thread is running");
  }
}
class Task implements Runnable {
  public void run() {
    System.out.println("Task is running");
  }
}
// new MyThread().start();
// new Thread(new Task()).start();
```

## Q12. What is thread synchronization? Why is it required?

1. **Meaning:** Thread synchronization makes sure that only one thread can access a shared resource at a given time.
2. **Need:** When two or more threads use the same resource together, they can produce unforeseen results (race condition).
3. **Monitors:** Java implements synchronization using monitors (locks).
4. **Synchronized method:** `synchronized void increment() { count++; }` lets only one thread run it at a time.
5. **Synchronized block:** `synchronized(object) { ... }` keeps the shared resource inside the block.

# UNIT IV: JAVA SERVER PAGES (JSP) AND JDBC – 5 MARKS

## Q1. What is JSP? State its advantages and explain the basic architecture of JSP.

**JavaServer Pages (JSP)** is a server-side technology that creates dynamic web applications by embedding Java code directly into HTML pages; it is an advanced version of Servlets.

1. **Easy to manage:** JSP separates UI and business logic and needs less code than Servlets.
2. **Dynamic and powerful:** It generates content in response to users and can use the complete range of Java APIs.
3. **Ready-made features:** It has predefined objects (request, response, session) and supports custom tags.
4. **Client and web server layers:** The browser sends a request; the web server processes it using the JSP engine.
5. **Database layer:** The backend works with the database, and the response goes back to the client as an HTML page.

## Q2. Explain the life cycle of a JSP page.

1. **Compilation:** If the page is new or modified, the JSP engine parses it, turns it into a servlet and compiles the servlet.
2. **Loading:** The compiled servlet class is loaded and an instance is created.
3. **Initialization:** The container calls `jspInit()` once, before any request, to open connections and files.
4. **Execution:** For every request it calls `_jspService(request, response)`, which generates the response.
5. **Cleanup:** When the JSP is removed from use, `jspDestroy()` releases database connections and closes open files.

## Q3. Differentiate between JSP declaration, scriptlet and expression elements with syntax.

| Basis | Declaration | Scriptlet | Expression |
| --- | --- | --- | --- |
| Syntax | `<%! ... %>` | `<% ... %>` | `<%= ... %>` |
| Purpose | Defines variables and methods. | Holds any amount of Java code. | Prints a value on the page. |
| Place in servlet | Outside `_jspService()`. | Inside `_jspService()`. | Inside `_jspService()`. |
| Semicolon | Used. | Used. | Not used. |
| Example | `<%! int count = 0; %>` | `<% count++; %>` | `<%= count %>` |

## Q4. Explain the page, include and taglib directives in JSP.

1. **Directive:** A directive gives instructions to the JSP container and affects the overall structure of the servlet; syntax `<%@ directive attribute="value" %>`.
2. **page:** It defines page settings such as imports, error page and buffering: `<%@ page import="java.util.*" %>`.
3. **include:** It includes another file during the translation phase: `<%@ include file="header.jsp" %>`.
4. **taglib:** It declares a tag library containing custom actions used in the page: `<%@ taglib uri="..." prefix="c" %>`.
5. **Position:** Page directives are coded at the top of the JSP page by convention.

## Q5. Explain the use of JSP actions such as include, forward, useBean, setProperty and getProperty.

1. **jsp:include:** Includes the content of another JSP, HTML or servlet in the current page: `<jsp:include page="header.jsp" />`.
2. **jsp:forward:** Forwards the current request to another page: `<jsp:forward page="success.jsp" />`.
3. **jsp:useBean:** Finds or creates a JavaBean object: `<jsp:useBean id="s" class="pack.Student" />`.
4. **jsp:setProperty:** Sets a property of the bean: `<jsp:setProperty name="s" property="name" value="Ravi" />`.
5. **jsp:getProperty:** Gets and prints a property of the bean: `<jsp:getProperty name="s" property="name" />`.

## Q6. What are JSP implicit objects? Explain any five.

**JSP implicit objects** (pre-defined variables) are objects that the JSP container makes available in every page without declaring them; there are nine.

1. **request:** The HttpServletRequest object associated with the request; it reads form data.
2. **response:** The HttpServletResponse object associated with the response to the client.
3. **out:** The PrintWriter object used to send output to the client.
4. **session:** The HttpSession object associated with the request; it keeps a user's data.
5. **application:** The ServletContext object associated with the application context.

## Q7. How can HTML be included in a JSP page? Explain with a simple example.

1. **HTML as it is:** A JSP page is an HTML page; plain HTML tags are written as usual.
2. **JSP elements inside:** Scriptlets and expressions are placed between the HTML tags.
3. **On the server:** The JSP engine runs the Java code and the HTML passes straight to the output.
4. **In the browser:** The browser receives only HTML, never the JSP code.
5. **Running:** The file is saved as `.jsp` and opened through the server, e.g. `http://localhost:8080/Project/hello.jsp`.

```text
<html>
<body>
  <h1>Welcome</h1>
  <% String name = "Asha"; %>
  <p>Hello, <%= name %></p>
</body>
</html>
```

**Output:** the page shows "Welcome" and "Hello, Asha".

## Q8. What is JDBC? State its purpose and list the basic steps used to connect a Java program to a database.

**JDBC (Java Database Connectivity)** is a standard Java API for database-independent connectivity between Java programs and a wide range of databases; it is used to connect, create and execute SQL statements and view or modify the records.

1. **Import:** `import java.sql.*;`.
2. **Connect:** `Connection con = DriverManager.getConnection(url, user, password);` (load the driver first with `Class.forName()` where needed).
3. **Create a statement:** `Statement st = con.createStatement();`.
4. **Execute and process:** `ResultSet rs = st.executeQuery("SELECT * FROM student");` and read rows with `rs.next()`; use `executeUpdate()` for insert, update and delete.
5. **Close:** `rs.close(); st.close(); con.close();`.
