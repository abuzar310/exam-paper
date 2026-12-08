# SECTION A

## Q1. (a)

**Object-Oriented Programming (OOP)** is an approach that modularizes programs by creating a partitioned memory area for both functions and data that can be used as templates for creating copies of such modules on demand. It divides a problem into objects, where Object = Method + Data. Examples: Java and C++.

## Q1. (b)

| Basis | Java | JDK |
| --- | --- | --- |
| Meaning | A high-level, object-oriented programming language used to write programs. | Java Development Kit: the software kit used to develop and run Java programs. |
| Contents | Language rules: syntax, keywords, classes and the API. | Compiler (`javac`), JRE with the JVM, debugger and other tools. |

## Q1. (c)

| Basis | final | finally |
| --- | --- | --- |
| Type | Keyword. | Code block. |
| Use | Restricts variables (constant), methods (cannot be overridden) and classes (cannot be inherited). | Exception-handling cleanup; runs after try-catch whether an exception occurs or not. |

## Q1. (d)

A **class** is the template or blueprint from which objects are created; it is declared with the keyword `class`. It groups data members (fields) and methods into one unit, and each object created from it gets its own copy of the fields, e.g. `class Student { int roll; void show() { } }`.

## Q1. (e)

A **constructor** is required to initialise an object when it is created: it gives starting values to the object's instance variables. It has the same name as the class, has no return type and is called automatically when the object is created with `new`.

## Q1. (f)

**Method overloading** allows a class to have multiple methods with the same name but different parameters (number or type); it is compile-time polymorphism. Yes, constructors can be overloaded: a class can have several constructors with different parameter lists, e.g. `Box()` and `Box(int l, int b)`; this is called **constructor overloading**.

## Q1. (g)

The **exception-handling keywords** are: **try** holds code that might throw an exception; **catch** handles the exception; **finally** holds cleanup code that runs whether an exception occurs or not; **throw** explicitly throws an exception; **throws** declares, in the method signature, the exceptions a method may throw.

## Q1. (h)

**sleep()** is a static method of the `Thread` class that pauses the current thread for a given time in milliseconds, e.g. `Thread.sleep(1000)`; the thread keeps its lock. **wait()** is a method of the `Object` class, called inside synchronized code, that makes a thread wait until another thread calls `notify()` or `notifyAll()`; it releases the lock.

## Q1. (i)

**Connection** is a JDBC interface with all methods for contacting a database. The connection object represents the communication context, i.e. all communication with the database is through the connection object only. It is obtained with `DriverManager.getConnection(url, user, password)`.

## Q1. (j)

The **JSP comment tag** `<%-- comment --%>` is used to write comments in a JSP page. The JSP container ignores it, so it is never sent to the browser, unlike an HTML comment `<!-- -->`, which can be seen in the page source.

# SECTION B

## Q2.

The letters a, e, i, o, u are vowels; every other letter is a consonant.

```java
import java.util.Scanner;

class VowelCheck {
  public static void main(String[] args) {
    Scanner sc = new Scanner(System.in);
    System.out.print("Enter a character: ");
    char c = sc.next().charAt(0);
    char ch = Character.toLowerCase(c);
    if (ch == 'a' || ch == 'e' || ch == 'i'
        || ch == 'o' || ch == 'u')
      System.out.println(c + " is a Vowel");
    else if (ch >= 'a' && ch <= 'z')
      System.out.println(c + " is a Consonant");
    else
      System.out.println(c + " is not an alphabet");
    sc.close();
  }
}
```

**Output:**

```text
Enter a character: e
e is a Vowel
Enter a character: K
K is a Consonant
```

## Q3.

| Basis | Interface | Abstract class |
| --- | --- | --- |
| Methods | Only abstract methods; since Java 8, default and static methods also. | Both abstract and non-abstract methods. |
| Variables | Only static and final variables. | Final, non-final, static and non-static variables. |
| Multiple inheritance | Supports multiple inheritance. | Does not support multiple inheritance. |
| Keyword | Declared with `interface`; used with `implements`. | Declared with `abstract`; used with `extends`. |
| Access of members | Members are public by default. | Members can be private, protected, etc. |

## Q4.

The conditional operator `condition ? value1 : value2` gives value1 when the condition is true, else value2.

```java
import java.util.Scanner;

class Largest {
  public static void main(String[] args) {
    Scanner sc = new Scanner(System.in);
    System.out.print("Enter three numbers: ");
    int a = sc.nextInt();
    int b = sc.nextInt();
    int c = sc.nextInt();
    int big = (a > b) ? (a > c ? a : c)
                      : (b > c ? b : c);
    System.out.println("Largest number = " + big);
    sc.close();
  }
}
```

**Output:**

```text
Enter three numbers: 25 78 40
Largest number = 78
```

## Q5.

1. **final keyword:** Declare the class with `final`, e.g. `final class A { }`; no class can inherit from it ("cannot inherit from final A").
2. **Private constructor:** Make every constructor `private` and create objects through a static method; a subclass cannot call `super()`, so the class cannot be extended.
3. **When to use a final variable:** When a value must not change after it is set, i.e. a constant, e.g. `final double PI = 3.14159;`.
4. **Initialising it:** A final variable gets its value only once, at declaration or in the constructor; `static final` is used for a constant shared by all objects.
5. **Common predefined final class:** `String` (java.lang.String) is the most common; `Math` and wrapper classes such as `Integer` are also final.

## Q6.

1. **Synchronized method:** A `synchronized` method can be run by only one thread at a time on an object, e.g. `synchronized void increment() { count++; }`, which prevents a race condition.
2. **Synchronized block:** `synchronized(object) { ... }` keeps the shared resource inside the block, so only one thread can access it at a time (done using monitors).
3. **Locks:** A `ReentrantLock` is locked with `lock()` before the shared code and released with `unlock()` after it.
4. **volatile:** A shared variable declared `volatile`, e.g. `volatile boolean running = true;`, is always read with its latest value, which avoids memory consistency errors.
5. **Atomic and thread-safe classes:** `AtomicInteger`, `ConcurrentHashMap` and `CopyOnWriteArrayList` are safe to share between threads without extra code.

## Q7.

1. **Yes:** One try block can be followed by any number of catch blocks, each handling a different type of exception.
2. **Only one runs:** When an exception occurs, the catch blocks are checked in order and only the first matching one is executed.
3. **Order:** A child exception (e.g. `ArithmeticException`) must be caught before its parent `Exception`; otherwise the compiler gives an error.
4. **Rest skipped:** After the matching catch block runs, the other catch blocks are skipped and control goes to finally or to the next statement.
5. **Benefit:** Each error gets its own message and handling, and the program continues instead of stopping abruptly.

```java
class MultiCatch {
  public static void main(String[] args) {
    try {
      int[] a = new int[5];
      a[5] = 30 / 0;
    } catch (ArithmeticException e) {
      System.out.println("Arithmetic Exception");
    } catch (ArrayIndexOutOfBoundsException e) {
      System.out.println("Array Index Exception");
    } catch (Exception e) {
      System.out.println("Other Exception");
    }
    System.out.println("Rest of the code");
  }
}
```

**Output:**

```text
Arithmetic Exception
Rest of the code
```

# SECTION C

## Q10.

### Logic

1. **Divisible by 4:** A year divisible by 4 is a leap year, e.g. 2024.
2. **Century years:** A year divisible by 100 is not a leap year, e.g. 1900.
3. **Divisible by 400:** A century year divisible by 400 is a leap year, e.g. 2000.
4. **Condition:** `(year % 4 == 0 && year % 100 != 0) || year % 400 == 0`.

### Program

```java
import java.util.Scanner;

class LeapYear {
  public static void main(String[] args) {
    Scanner sc = new Scanner(System.in);
    System.out.print("Enter a year: ");
    int year = sc.nextInt();
    if ((year % 4 == 0 && year % 100 != 0)
        || year % 400 == 0)
      System.out.println(year + " is a Leap Year");
    else
      System.out.println(year + " is not a Leap Year");
    sc.close();
  }
}
```

### Output

```text
Enter a year: 2024
2024 is a Leap Year
Enter a year: 1900
1900 is not a Leap Year
Enter a year: 2000
2000 is a Leap Year
```

### Explanation

5. **Scanner:** `Scanner sc = new Scanner(System.in)` reads the year from the keyboard with `nextInt()`.
6. **% operator:** It gives the remainder; a remainder of 0 means the year is exactly divisible.
7. **&& and ||:** `&&` joins "divisible by 4" and "not divisible by 100"; `||` also accepts a year divisible by 400.
8. **if-else:** When the condition is true the program prints "Leap Year", otherwise "not a Leap Year".

## Q11.

### Advantages of packages

1. **Organisation:** Related classes and interfaces are grouped together like folders, so they are easy to find and use.
2. **No naming conflicts:** Two classes in different packages can have the same name; the package name tells them apart, e.g. `java.util.Date` and `java.sql.Date`.
3. **Access protection:** Protected and default members can be used only inside the package, so packages control access.
4. **Reusability:** Classes defined in a package can be easily reused in other programs with the `import` statement.
5. **Easy maintenance:** Packages separate the design and coding phases and make large programs easier to maintain.

### Types of packages (two types)

6. **Built-in packages:** Packages from the Java API, a library of prewritten classes included in the Java Development Environment, used with `import`.
7. **java.lang and java.util:** `java.lang` has the core classes (String, Math, System) and is imported automatically; `java.util` has Scanner, ArrayList, date and time, and random numbers.
8. **java.io and java.net:** `java.io` handles input and output through data streams and files; `java.net` handles networking with sockets and URL. Example: `import java.util.Scanner;` or `import java.util.*;`.
9. **User-defined packages:** Created by the programmer with the `package` statement, which must be the first statement of the program, e.g. `package mypack;`.
10. **Using a user-defined package:** Compile with `javac -d . Test.java`, then use the class in another program with `import mypack.Test;`.

```java
// File: mypack/Test.java
package mypack;
public class Test {
  public void show() {
    System.out.println("Hello");
  }
}

// File: Demo.java
import mypack.Test;
class Demo {
  public static void main(String args[]) {
    Test t = new Test();
    t.show();
  }
}
```

**Output:** Hello

## Q12.

![Fig: Life cycle of JSP](jsp-life-cycle.png)

### Compilation

1. **Checking:** When a browser asks for a JSP, the JSP engine checks whether the page has never been compiled or has been modified since it was last compiled.
2. **Parsing:** If so, the JSP engine first parses the JSP page.
3. **Translation:** The JSP is turned into a servlet (a .java file).
4. **Compiling:** The servlet is compiled into a .class file, which is loaded and an instance is created.

### Initialization

5. **jspInit():** When the container loads a JSP, it invokes `jspInit()` before servicing any requests; it is overridden for JSP-specific initialisation.
6. **Once only:** Initialisation is done only once; database connections are opened, files are opened and lookup tables are created here.

### Execution

7. **_jspService():** Every time a browser requests the loaded and initialised JSP, the JSP engine invokes `_jspService(HttpServletRequest request, HttpServletResponse response)`.
8. **Response:** It is invoked on a per-request basis, generates the response for that request and handles all seven HTTP methods (GET, POST, DELETE, etc.).

### Cleanup

9. **jspDestroy():** When the container removes the JSP from use, it calls `jspDestroy()`, the JSP equivalent of the servlet's destroy method.
10. **Releasing resources:** It is overridden to perform cleanup, such as releasing database connections or closing open files.
