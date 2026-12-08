# unit 4 java server pages

Text copy of `unit-4-java-server-pages.pdf` (extracted from the PDF's text layer, page by page).

## Page 1

```text
JAVA

UNIT - 4 : JAVA SERVER PAGES

Introduction:
​      JavaServer Pages (JSP) is a server-side technology that creates dynamic web
applications. It allows developers to embed Java code directly into HTML pages
and it makes web development more efficient.

​     JSP is an advanced version of Servlets. It provides enhanced capabilities for
building scalable and platform-independent web pages.

How is JSP More Advantageous than Servlets?

JSP simplifies web development by combining the strengths of Java with the
flexibility of HTML. Some advantages of JSP over Servlets are listed below:
       ●​ JSP code is easier to manage than Servlets as it separates UI and business
          logic.
       ●​ JSP minimizes the amount of code required for web applications.
       ●​ Generate content dynamically in response to user interactions.
       ●​ It provides access to the complete range of Java APIs for robust
          application development.
       ●​ JSP is suitable for applications with growing user bases.

Key Features of JSP

       ●​ It is platform-independent; we can write once, run anywhere.
       ●​ It simplifies database interactions for dynamic content.
       ●​ It contains predefined objects like request, response, session and
          application, reducing development time.
       ●​ It has built-in mechanisms for exception and error management.
       ●​ It supports custom tags and tag libraries.

Brunda P,Don Bosco, CTA​   ​     ​      ​     ​        ​   ​     ​       ​   1
```

## Page 2

```text
JAVA

JSP Architecture
JSP follows a three-layer architecture:
       ●​ Client Layer: The browser sends a request to the server.
       ●​ Web Server Layer: The server processes the request using a JSP engine.
       ●​ Database/Backend Layer: Interacts with the database and returns the
          response to the client.

Differences Between JSP and Servlets

Steps to Create a JSP Application

Brunda P,Don Bosco, CTA​   ​        ​     ​   ​     ​     ​     ​    ​     2
```

**Figure(s) on this page:** (1) JSP architecture: Client → JSP Request → Web Server (JSP Engine) ↔ DB; Web Server → HTML page → Client.
(2) Table, JSP vs Servlet:
| Features | JSP | Servlet |
|---|---|---|
| Code length | JSP requires less code | Servlets require more code |
| Ease of use | JSP is simple to use | Servlet is more complex to use |
| Dynamic content | Easily embedded in HTML | Requires HTML generation in code |
| Page maintenance | Easier to maintain | More challenging |

## Page 3

```text
JAVA

JSP (JavaServer Pages) is a technology used to create dynamic web applications by
embedding Java code directly into HTML pages. Follow these simple steps to
create your first JSP application.
Prerequisite:

       ●​ Install Java JDK (8 or above)
       ●​ Install Eclipse IDE (or any IDE with web support)
       ●​ Download and configure Apache Tomcat server in Eclipse

Step 1: Create a Dynamic Web Project

       ●​ Open Eclipse -> File ->New ->Dynamic Web Project
       ●​ Enter project name (e.g., JSPDemo)
       ●​ Select Target Runtime (Apache Tomcat)
       ●​ Finish setup and Eclipse will generate basic project structure

Step 2: Create a JSP File

       ●​ Right-click on WebContent or webapp folder -> New ->JSP File
       ●​ Name your file (e.g., hello.jsp)
       ●​ Add HTML and Java code (example below):

Here is an example to demonstrate how JSP can generate dynamic content:
hello.jsp:
<!DOCTYPE html>
<html>
<body>

Brunda P,Don Bosco, CTA​    ​    ​      ​     ​     ​      ​     ​         ​   3
```

## Page 4

```text
JAVA

  Hello! The time is now <%= new java.util.Date() %>
</body>
</html>

Explanation:
       ●​ The <%= %> tags enclose a Java expression.
       ●​ new java.util.Date() expression retrieves the current date and time.
       ●​ When the JSP page is loaded in the browser, the Java expression is
          evaluated at runtime and output is embedded into the HTML.

Step 3: Running a Simple JSP Page

Steps to Run JSP
       1.​ Save a JSP file using the .jsp extension (e.g., hello.jsp).
       2.​ Start server (e.g., Apache Tomcat).
       3.​ Place your application inside the appropriate folder (e.g., webapps for
          Tomcat).
       4.​ Open the browser and enter the JSP page URL:

http://localhost:8080/JSPDemo/hello.jsp

The JSP file is compiled and executed.

JSP Elements

We will learn several elements available in JSP with suitable examples. In JSP
elements can be divided into 4 different types.
       ●​ Expression

Brunda P,Don Bosco, CTA​   ​      ​      ​       ​     ​      ​      ​   ​       4
```

## Page 5

```text
JAVA

       ●​ Scriptlets
       ●​ Directives
       ●​ Declarations

1. Expression

This tag is used to output any data on the generated page. These data are
automatically converted to a string and printed on the output stream.
Syntax:
<%= "Anything" %>

Note: JSP Expressions start with Syntax of JSP Expressionare with <%=and ends
with %>. Between these, you can put anything that will convert to the String and
that will be displayed.
Example:
<%="HelloWorld!" %>

2. Scriplets

This allows inserting any amount of valid Java code. These codes are placed in the
_jspService() method by the JSP engine.
Syntax:
<%

  // Java codes

%>

Brunda P,Don Bosco, CTA​   ​   ​     ​      ​     ​     ​      ​     ​     5
```

## Page 6

```text
JAVA

Note: JSP Scriptlets begin with <% and ends %> . We can embed any amount of
Java code in the JSP Scriptlets. JSP Engine places these codes in the _jspService()
method.
Example:
<%​
  String name = "Hello";​
out.println("Hello, " + name);​
%>

Variables available to the JSP Scriptlets are:
       ●​ Request
       ●​ Response
       ●​ Session
       ●​ Out

3. Directives

A JSP directive starts with <%@ characters. In the directives, we can import
packages, define error-handling pages or configure session information for the JSP
page.
Syntax:
<%@ directive attribute="value" %>

Types of Directives:
      ●​ page: It defines page settings.
       ●​ include: It includes other files.
       ●​ taglib: It declares a custom tag library.

4. Declarations

Brunda P,Don Bosco, CTA​   ​      ​      ​       ​    ​   ​    ​      ​     6
```

## Page 7

```text
JAVA

This is used for defining functions and variables to be used in the JSP.
Syntax:
<%!​
//java codes​
%>

Note: JSP Declaratives begin with <%! and ends %> with We can embed any
amount of java code in the JSP Declaratives. Variables and functions defined in the
declaratives are class-level and can be used anywhere on the JSP page.
Example:
<%@ page import="java.util.*" %>
<html>
<body>
  <%!
       Date theDate = new Date();
       Date getDate() {
           System.out.println("In getDate() method");
           return theDate;
       }
  %>
  Hello! The time is now <%= getDate() %>
</body>
</html>

Example of a JSP Web Page

Brunda P,Don Bosco, CTA​     ​     ​     ​     ​        ​   ​     ​        ​   7
```

## Page 8

```text
JAVA

<!DOCTYPE html>
<html>
<head>
  <title>A Web Page</title>
</head>
<body>
  <% out.println("Hello there!"); %>
</body>
</html>

Why Use JSP?

JSP is powerful because it allows us :
       ●​ Embed Java logic directly into HTML.
       ●​ To create dynamic pages that respond to user actions.
       ●​ To customize content for each user or session.

JSP LIFE CYCLE:

A JSP life cycle is defined as the process from its creation till the destruction. This
is similar to a servlet life cycle with an additional step which is required to compile
a JSP into servlet.

Paths Followed By JSP
The following are the paths followed by a JSP −

   ​   Compilation

Brunda P,Don Bosco, CTA​   ​     ​       ​    ​      ​      ​      ​     ​      8
```

## Page 9

```text
JAVA

   ​   Initialization
   ​   Execution
   ​   Cleanup

The four major phases of a JSP life cycle are very similar to the Servlet Life Cycle.
The four phases have been described below −

JSP Compilation:
When a browser asks for a JSP, the JSP engine first checks to see whether it needs
to compile the page. If the page has never been compiled, or if the JSP has been
modified since it was last compiled, the JSP engine compiles the page.

The compilation process involves three steps −

   ➢​Parsing the JSP.
   ➢​Turning the JSP into a servlet.
   ➢​Compiling the servlet.

JSP Initialization:

Brunda P,Don Bosco, CTA​   ​    ​      ​     ​      ​     ​      ​       ​    9
```

**Figure(s) on this page:** JSP life cycle: Initialization – jspInit(); Main logic – _jspService() (request → response, the request life cycle); Shutdown – jspDestroy().

## Page 10

```text
JAVA

When a container loads a JSP it invokes the jspInit() method before servicing any
requests. If you need to perform JSP-specific initialization, override the jspInit()
method −

public void jspInit(){

    // Initialization code...

}

Typically, initialization is performed only once and as with the servlet init method,
you generally initialize database connections, open files, and create lookup tables
in the jspInit method.

JSP Execution:
This phase of the JSP life cycle represents all interactions with requests until the
JSP is destroyed.

Whenever a browser requests a JSP and the page has been loaded and initialized,
the JSP engine invokes the _jspService() method in the JSP.

The _jspService() method takes an HttpServletRequest                        and    an
HttpServletResponse as its parameters as follows −

void _jspService(HttpServletRequest request, HttpServletResponse response) {
    // Service handling code...
}
The _jspService() method of a JSP is invoked on request basis. This is responsible
for generating the response for that request and this method is also responsible for
generating responses to all seven of the HTTP methods, i.e, GET, POST, DELETE,
etc.

JSP Cleanup:

Brunda P,Don Bosco, CTA​        ​   ​   ​    ​      ​     ​      ​      ​     10
```

## Page 11

```text
JAVA

The destruction phase of the JSP life cycle represents when a JSP is being removed
from use by a container.

The jspDestroy() method is the JSP equivalent of the destroy method for servlets.
Override jspDestroy when you need to perform any cleanup, such as releasing
database connections or closing open files.

The jspDestroy() method has the following form −

public void jspDestroy() {
  // Your cleanup code goes here.
}

SCRIPTING ELEMENTS:

JavaServer Pages (JSP) is a technology used to create dynamic web pages using
Java. It allows you to embed Java code directly into HTML pages and the code
runs on the server to generate content before sending the page to the user.
JSP has three scripting elements:
       1.​ Scriptlet tag
       2.​ Expression tag
       3.​ Declaration tag

Scriptlet tag
This tag allows users to insert Java code in JSP. When a user sends a request, the
Java code inside this tag(<% %>) runs on the server and helps generate the
response.

<html>

<body>

<% out.print("hello, how are you"); %> <!-- scriptlet tag -->

Brunda P,Don Bosco, CTA​     ​   ​    ​     ​      ​     ​      ​    ​     11
```

## Page 12

```text
JAVA

</body>

</html>

Explanation
       ●​ The syntax of a scriptlet tag in JSP is: <% Java code %>.
       ●​ You can write Java code inside this tag, which runs on the server.
       ●​ In Java, we use System.out.println() to print to the console (server log).
       ●​ In JSP, we use out.print() to write content to the webpage.
       ●​ out is a predefined object in JSP that sends output to the client browser,
          not the server console.

Implementation of JSP Scriptlet Tag
Step 1. Create a New Dynamic Web Project
       ●​ Go to: File ->New ->Dynamic Web Project
       ●​ Project Name: Geeks
       ●​ Target Runtime: Select Apache Tomcat v9.0 (or any installed version)
       ●​ Dynamic Web Module Version: 3.1
       ●​ Click Finish

Step 2: Create index.html file.
Right-click on WebContent -> New -> Html File
       ●​ File name: index.html.

<!--index.html -->
<!-- Example of JSP code which prints the Username -->
<html>
<body>

Brunda P,Don Bosco, CTA​   ​        ​   ​     ​      ​      ​     ​      ​      12
```

## Page 13

```text
JAVA

<form action="Geeks.jsp">
<!-- move the control to Geeks.jsp when Submit button is click -->

Enter Username:
<input type="text" name="username">
<input type="submit" value="Submit"><br/>
</form>
</body>
</html>

Step 3: Create hello.jsp file.
Right-click on WebContent -> New -> JSP File
       ●​ File name: hello.jsp

<%@ page language="java" contentType="text/html; charset=UTF-8"

  pageEncoding="UTF-8"%>

<!DOCTYPE html PUBLIC "-//W3C//DTD HTML 4.01 Transitional//EN"

"http://www.w3.org/TR/html4/loose.dtd">

<html>

<head>

<meta http-equiv="Content-Type" content="text/html;

charset=UTF-8">

<title>Insert title here</title>

</head>

Brunda P,Don Bosco, CTA​    ​      ​   ​    ​      ​     ​     ​     ​   13
```

## Page 14

```text
JAVA

<body>

<%

String name=request.getParameter("username");

out.print("Hello "+name);

%>

</body>

</html>

Run Project in Eclipse with Apache Tomcat

Right-click project ->Run As ->Run on Server (select Apache Tomcat). And access
in Browser using a given url.

http://localhost:8080/Geeks/

output

click submit:

Brunda P,Don Bosco, CTA​   ​    ​   ​       ​   ​     ​     ​     ​     14
```

**Figure(s) on this page:** Browser output: localhost:8080/Geeks/ with 'Enter Username: Geeks' and a Submit button.

## Page 15

```text
JAVA

JSP - SCRIPTLING ELEMENTS:

Java provides various scripting elements that allow you to insert Java code from
your JSP code into the servlet. Scripting elements have different components that
are allowed by JSP. Understanding each of these components is essential to writing
code in JSP. Let us discuss each of the components in detail.

JSP - DIRECTIVES:

A JSP directive affects the overall structure of the servlet class. It usually has the
following form −

<%@ directive attribute = "value" %>

Directives can have a number of attributes which you can list down as key-value
pairs and separated by commas.

The blanks between the @ symbol and the directive name, and between the last
attribute and the closing %>, are optional.

There are three types of directive tag −

Brunda P,Don Bosco, CTA​   ​     ​     ​      ​     ​      ​      ​     ​      15
```

**Figure(s) on this page:** Browser output: localhost:8080/Geeks/Geeks.jsp?username=Geeks shows 'Hello Geeks'.

## Page 16

```text
JAVA

 S.No.    Directive & Description

          <%@ page ... %>
 1        Defines page-dependent attributes, such as scripting language,
          error page, and buffering requirements.

          <%@ include ... %>
 2
          Includes a file during the translation phase.

          <%@ taglib ... %>
 3
          Declares a tag library, containing custom actions, used in the page

JSP - The page Directive
The page directive is used to provide instructions to the container. These
instructions pertain to the current JSP page. You may code page directives
anywhere in your JSP page. By convention, page directives are coded at the top of
the JSP page.

Following is the basic syntax of the page directive −

<%@ page attribute = "value" %>

You can write the XML equivalent of the above syntax as follows −

<jsp:directive.page attribute = "value" />

Attributes

Following table lists out the attributes associated with the page directive −

Brunda P,Don Bosco, CTA​   ​     ​      ​     ​      ​      ​     ​      ​      16
```

## Page 17

```text
JAVA

 S.No.   Attribute & Purpose

         buffer
 1
         Specifies a buffering model for the output stream.

         autoFlush
 2
         Controls the behavior of the servlet output buffer.

         contentType
 3
         Defines the character encoding scheme.

         errorPage
 4       Defines the URL of another JSP that reports on Java unchecked
         runtime exceptions.

         isErrorPage
 5       Indicates if this JSP page is a URL specified by another JSP page's
         errorPage attribute.

         extends
 6
         Specifies a superclass that the generated servlet must extend.

         import
 7       Specifies a list of packages or classes for use in the JSP as the Java
         import statement does for Java classes.

         info
 8       Defines a string that can be accessed with the servlet's
         getServletInfo() method.

Brunda P,Don Bosco, CTA​   ​    ​     ​      ​      ​     ​      ​        ​   17
```

## Page 18

```text
JAVA

          isThreadSafe
 9
          Defines the threading model for the generated servlet.

          language
 10
          Defines the programming language used in the JSP page.

          session
 11       Specifies whether or not the JSP page participates in HTTP
          sessions

          isELIgnored
 12       Specifies whether or not the EL expression within the JSP page
          will be ignored.

          isScriptingEnabled
 13
          Determines if the scripting elements are allowed for use.

Check for more details related to all the above attributes at Page directive.

The include Directive:
The include directive is used to include a file during the translation phase. This
directive tells the container to merge the content of other external files with the
current JSP during the translation phase. You may code the include directives
anywhere in your JSP page.

The general usage form of this directive is as follows −

<%@ include file = "relative url" >

Brunda P,Don Bosco, CTA​     ​   ​      ​     ​      ​      ​      ​     ​      18
```

## Page 19

```text
JAVA

The filename in the include directive is actually a relative URL. If you just specify
a filename with no associated path, the JSP compiler assumes that the file is in the
same directory as your JSP.

You can write the XML equivalent of the above syntax as follows −

<jsp:directive.include file = "relative url" />

For more details related to include directive, check the Include Directive.

The taglib Directive:
The JavaServer Pages API allows you to define custom JSP tags that look like
HTML or XML tags and a tag library is a set of user-defined tags that implement
custom behavior.

The taglib directive declares that your JSP page uses a set of custom tags, identifies
the location of the library, and provides means for identifying the custom tags in
your JSP page.

The taglib directive follows the syntax given below −

<%@ taglib uri="uri" prefix = "prefixOfTag" >

Here, the uri attribute value resolves to a location the container understands and the
prefix attribute informs a container what bits of markup are custom actions.

You can write the XML equivalent of the above syntax as follows −

<jsp:directive.taglib uri = "uri" prefix = "prefixOfTag" />

For more details related to the taglib directive, check the Taglib Directive.

Brunda P,Don Bosco, CTA​   ​      ​      ​        ​   ​       ​   ​      ​      19
```

## Page 20

```text
JAVA

JSP Actions Tag:

In Java, JavaServer Pages can provide action tags that can enable the developers to
perform specific tasks including the other files, forwarding the requests, and
manipulating the session data within the JSP documents. Action tags are denoted
by the <jsp: ..> syntax and it is used to perform the dynamic actions on the server
side of the JSP applications.

Understanding of the JSP Action Tags
JSP action tags are the special tags that can be used to provide instructions to the
JSP container on how to manage the server-side actions. It can be enclosed with the
<jsp: .. > tags and it can allow the developers to perform various tasks such as
including other files, forwarding the requests, and manipulating the session
attributes.

List of the Commonly used JSP Action Tags in JSP

Tag Name      Syntax                       Description              Example

                                           It can be used
                                           to include the
Include       <jsp:include                                          <jsp:include
                                           content of the
Tag           page="filename.jsp" />                                page="header.jsp" />
                                           other
                                           resources like
                                           the           JSP,

Brunda P,Don Bosco, CTA​   ​    ​      ​         ​   ​          ​       ​     ​     20
```

## Page 21

```text
JAVA

                                           HTML,              or
                                           servlet in the
                                           current          JSP
                                           page.

                                           This tag can
                                           be        used     to
                                           forward           the
                                           current request
              <jsp:forward                 to         another
Forward                                                                <jsp:forward
              page="destination.jsp"       resource         like
Tag                                                                    page="success.jsp" />
              />                           the              JSP,
                                           HTML,              or
                                           servlet without
                                           the         client's
                                           knowledge.

              <jsp:setProperty             This tag can
setProperty
              name="beanName"              be used to set              <jsp:setProperty
Tag
              property="propertyNam        the properties              name="user"
              e"                           of                the

Brunda P,Don Bosco, CTA​   ​     ​     ​         ​      ​          ​       ​     ​        21
```

## Page 22

```text
JAVA

              value="propertyValue"       JavaBean                  property="username"
              />                          component of              value="John" />
                                          the JSP pages.

                                          This tag can
                                          be       used    to
              <jsp:getProperty                                      <jsp:getProperty
                                          retrieve        the
getPropert    name="beanName"                                       name="user"
                                          properties       of
y             property="propertyNam                                 property="username"
                                          the JavaBean
              e" />                                                 />
                                          component of
                                          the JSP pages.

                                          This tag can
              <jsp:useBean                be       used    to       <jsp:useBean
useBean       id="beanId"                 instantiate the           id="user"
Tag           class="packageName.cl       JavaBean                  class="com.example.
              assName" />                 component or              User" />
                                          retrieve        the
                                          existing

Brunda P,Don Bosco, CTA​   ​     ​    ​        ​      ​         ​        ​      ​      22
```

## Page 23

```text
JAVA

                                           instance of the
                                           JSP pages.

                                           It can be used
                                           to generate the
                                                                          <jsp:plugin
              <jsp:plugin                  HTML                code
                                                                          type="applet"
plugin Tag    type="pluginType"            for                  the
                                                                          code="MyApplet.clas
              code="pluginCode" />         browser
                                                                          s" />
                                           specific
                                           plugin.

                                           This tag can
                                           be        used        to
              <jsp:attribute               define               the
                                                                          <jsp:attribute
attribute     name="attributeName"         attributes
                                                                          name="color"
tag           value="attributeValue"       values for the
                                                                          value="blue" />
              />                           custom actions
                                           of        the       JSP
                                           pages.

Brunda P,Don Bosco, CTA​    ​   ​      ​         ​         ​          ​       ​      ​      23
```

## Page 24

```text
JAVA

                                              This tag can
                                              be       used    to
                                                                        <jsp:body> <p>This
                                              define          the
               <jsp:body> <!-- Body                                     is       the    body
Body Tag                                      body      content
               Content --> </jsp:body>                                  content.</p>
                                              for the custom
                                                                        </jsp:bod
                                              actions of the
                                              JSP pages.

Example Project of The Action Tags
We can develop a simple JSP that can demonstrate all actions tags of the JSP
project.

JSP - Actions
Action elements are basically predefined functions. The following table lists out
the available JSP actions −

 S.No.     Syntax & Purpose

           jsp:include
 1
           Includes a file at the time the page is requested.

           jsp:useBean
 2
           Finds or instantiates a JavaBean.

           jsp:setProperty
 3
           Sets the property of a JavaBean.

Brunda P,Don Bosco, CTA​   ​      ​      ​         ​      ​         ​        ​      ​   24
```

## Page 25

```text
JAVA

          jsp:getProperty
 4
          Inserts the property of a JavaBean into the output.

          jsp:forward
 5
          Forwards the requester to a new page.

          jsp:plugin
 6        Generates browser-specific code that makes an OBJECT or
          EMBED tag for the Java plugin.

          jsp:element
 7
          Defines XML elements dynamically.

          jsp:attribute
 8
          Defines dynamically-defined XML element's attribute.

          jsp:body
 9
          Defines dynamically-defined XML element's body.

          jsp:text
 10       Used to write template text in JSP pages and documents.

Common Attributes:
There are two attributes that are common to all Action elements: the id attribute
and the scope attribute.

Id attribute:

The id attribute uniquely identifies the Action element, and allows the action to be
referenced inside the JSP page. If the Action creates an instance of an object, the id
value can be used to reference it through the implicit object PageContext.

Scope attribute:

This attribute identifies the lifecycle of the Action element. The id attribute and the
scope attribute are directly related, as the scope attribute determines the lifespan of

Brunda P,Don Bosco, CTA​   ​     ​      ​     ​      ​      ​     ​      ​      25
```

## Page 26

```text
JAVA

the object associated with the id. The scope attribute has four possible values: (a)
page, (b)request, (c)session, and (d) application.

The <jsp:include> Action
This action lets you insert files into the page being generated. The syntax looks like
this −

<jsp:include page = "relative URL" flush = "true" />

Unlike the include directive, which inserts the file at the time the JSP page is
translated into a servlet, this action inserts the file at the time the page is requested.

Following table lists out the attributes associated with the include action −

 S.No.    Attribute & Description

          page
 1
          The relative URL of the page to be included.

          flush
 2        The boolean attribute determines whether the included resource has
          its buffer flushed before it is included.

Example

Let us define the following two files (a)date.jsp and (b) main.jsp as follows −

Following is the content of the date.jsp file −

<p>Today's date: <%= (new java.util.Date()).toLocaleString()%></p>

Following is the content of the main.jsp file −
<html>
 <head>
    <title>The include Action Example</title>
 </head>

Brunda P,Don Bosco, CTA​   ​      ​      ​        ​    ​      ​      ​      ​      26
```

## Page 27

```text
JAVA

  <body>
    <center>
      <h2>The include action Example</h2>
      <jsp:include page = "date.jsp" flush = "true" />
    </center>
  </body>
</html>

Let us now keep all these files in the root directory and try to access main.jsp. You
will receive the following output −

The include action Example

 Today's date: 12-Sep-2010 14:54:22

The <jsp:useBean> Action
The useBean action is quite versatile. It first searches for an existing object
utilizing the id and scope variables. If an object is not found, it then tries to create
the specified object.

The simplest way to load a bean is as follows −

<jsp:useBean id = "name" class = "package.class" />

Once a bean class is loaded, you can use jsp:setProperty and jsp:getProperty
actions to modify and retrieve the bean properties.

Following table lists out the attributes associated with the useBean action −

 S.No.    Attribute & Description

          class
 1
          Designates the full package name of the bean.

Brunda P,Don Bosco, CTA​   ​     ​      ​      ​      ​     ​      ​      ​      27
```

## Page 28

```text
JAVA

         type
 2
         Specifies the type of the variable that will refer to the object.

         beanName
 3       Gives the name of the bean as specified by the instantiate ()
         method of the java.beans.Beans class.

Let us now discuss the jsp:setProperty and the jsp:getProperty actions before
giving a valid example related to these actions.

The <jsp:setProperty> Action
The setProperty action sets the properties of a Bean. The Bean must have been
previously defined before this action. There are two basic ways to use the
setProperty action −

You can use jsp:setProperty after, but outside of a jsp:useBean element, as given
below −

<jsp:useBean id = "myName" ... />
...
<jsp:setProperty name = "myName" property = "someProperty" .../>

In this case, the jsp:setProperty is executed regardless of whether a new bean was
instantiated or an existing bean was found.

A second context in which jsp:setProperty can appear is inside the body of a
jsp:useBean element, as given below −

<jsp:useBean id = "myName" ... >
  ...
  <jsp:setProperty name = "myName" property = "someProperty" .../>
</jsp:useBean>

Brunda P,Don Bosco, CTA​   ​     ​      ​     ​      ​      ​      ​         ​   28
```

## Page 29

```text
JAVA

Here, the jsp:setProperty is executed only if a new object was instantiated, not if an
existing one was found.

Following table lists out the attributes associated with the setProperty action −

 S.No.   Attribute & Description

         name
 1       Designates the bean the property of which will be set. The Bean
         must have been previously defined.

         property
         Indicates the property you want to set. A value of "*" means that
 2
         all request parameters whose names match bean property names
         will be passed to the appropriate setter methods.

         value
         The value that is to be assigned to the given property. The the
 3
         parameter's value is null, or the parameter does not exist, the
         setProperty action is ignored.

         param
         The param attribute is the name of the request parameter whose
 4
         value the property is to receive. You can't use both value and
         param, but it is permissible to use neither.

The <jsp:getProperty> Action
The getProperty action is used to retrieve the value of a given property and convert
it to a string, and finally insert it into the output.

The getProperty action has only two attributes, both of which are required. The
syntax of the getProperty action is as follows −

<jsp:useBean id = "myName" ... />
...
<jsp:getProperty name = "myName" property = "someProperty" .../>

Brunda P,Don Bosco, CTA​   ​     ​     ​      ​      ​     ​      ​      ​     29
```

## Page 30

```text
JAVA

Following table lists out the required attributes associated with the getProperty
action −

 S.No.     Attribute & Description

           name
 1         The name of the Bean that has a property to be retrieved. The Bean
           must have been previously defined.

           property
 2         The property attribute is the name of the Bean property to be
           retrieved.

Example

Let us define a test bean that will further be used in our example −

/* File: TestBean.java */
package action;

public class TestBean {
  private String message = "No message specified";

    public String getMessage() {
      return(message);
    }
    public void setMessage(String message) {
      this.message = message;
    }
}

Compile the above code to the generated TestBean.class file and make sure that
youcopied                 the                  TestBean.class               in
C:\apache-tomcat-7.0.2\webapps\WEB-INF\classes\action       folder and     the
CLASSPATH variable should also be set to this folder −

Brunda P,Don Bosco, CTA​    ​   ​      ​       ​    ​      ​     ​     ​    30
```

## Page 31

```text
JAVA

Now use the following code in the main.jsp file. This loads the bean and sets/gets a
simple String parameter −

<html>
   <head>
   <title>Using JavaBeans in JSP</title>
 </head>
 <body>
   <center>
     <h2>Using JavaBeans in JSP</h2>
     <jsp:useBean id = "test" class = "action.TestBean" />
     <jsp:setProperty name = "test" property = "message"
       value = "Hello JSP..." />

      <p>Got message....</p>
      <jsp:getProperty name = "test" property = "message" />
    </center>
  </body>
</html>

Let us now try to access main.jsp, it would display the following result −

Using JavaBeans in JSP
Got message....
Hello JSP...

The <jsp:forward> Action:
The forward action terminates the action of the current page and forwards the
request to another resource such as a static page, another JSP page, or a Java
Servlet.

Following is the syntax of the forward action −

<jsp:forward page = "Relative URL" />

Brunda P,Don Bosco, CTA​   ​    ​      ​     ​      ​     ​      ​     ​     31
```

## Page 32

```text
JAVA

Following table lists out the required attributes associated with the forward action
−

 S.No.    Attribute & Description

          page
 1        Should consist of a relative URL of another resource such as a
          static page, another JSP page, or a Java Servlet.

Example

Let us reuse the following two files (a) date.jsp and (b) main.jsp as follows −

Following is the content of the date.jsp file −

<p>Today's date: <%= (new java.util.Date()).toLocaleString()%></p>

Following is the content of the main.jsp file −

<html>
  <head>
    <title>The include Action Example</title>
  </head>
    <body>
    <center>
      <h2>The include action Example</h2>
      <jsp:forward page = "date.jsp" />
    </center>
  </body>
</html>

Let us now keep all these files in the root directory and try to access main.jsp. This
would display the result as below.

The <jsp:text> Action

Brunda P,Don Bosco, CTA​   ​     ​      ​         ​   ​    ​      ​     ​         32
```

## Page 33

```text
JAVA

The <jsp:text> action can be used to write the template text in JSP pages and
documents. Following is the simple syntax for this action −

<jsp:text>Template data</jsp:text>

The body of the template cannot contain other elements; it can only contain text
and EL expressions (Note − EL expressions are explained in a subsequent chapter).
Note that in XML files, you cannot use expressions such as ${whatever > 0},
because the greater than signs are illegal. Instead, use the gt form, such as
${whatever gt 0} or an alternative is to embed the value in a CDATA section.

<jsp:text><![CDATA[<br>]]></jsp:text>

If you need to include a DOCTYPE declaration, for instance for XHTML, you
must also use the <jsp:text> element as follows −

<jsp:text><![CDATA[<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0
Strict//EN"

 "DTD/xhtml1-strict.dtd">]]></jsp:text>

 <head><title>jsp:text action</title></head>

 <body>

   <books><book><jsp:text>

       Welcome to JSP Programming

   </jsp:text></book></books>

 </body>

</html>

JSP Implicit Objects are also called pre-defined variables.

Following table lists out the nine Implicit Objects that JSP supports −

Brunda P,Don Bosco, CTA​   ​    ​      ​     ​      ​      ​     ​        ​   33
```

## Page 34

```text
JAVA

Sl.No. Object & Description

         request
1        This is the HttpServletRequest object associated with the request.

         response
2        This is the HttpServletResponse object associated with the
         response to the client.

         out
3
         This is the PrintWriter object used to send output to the client.

         session
4
         This is the HttpSession object associated with the request.

         application
5        This is the ServletContext object associated with the application
         context.

         config
6
         This is the ServletConfig object associated with the page.

         pageContext
7        This encapsulates use of server-specific features like higher
         performance JspWriters.

         page
8        This is simply a synonym for this, and is used to call the methods
         defined by the translated servlet class.

         Exception
9        The Exception object allows the exception data to be accessed by
         designated JSP.

The request Object:

Brunda P,Don Bosco, CTA​   ​    ​      ​      ​     ​      ​      ​     ​     34
```

## Page 35

```text
JAVA

The request object is an instance of a javax.servlet.http.HttpServletRequest object.
Each time a client requests a page the JSP engine creates a new object to represent
that request.

The request object provides methods to get the HTTP header information including
form data, cookies, HTTP methods etc.

The response Object:
The response object is an instance of a javax.servlet.http.HttpServletResponse
object. Just as the server creates the request object, it also creates an object to
represent the response to the client.

The response object also defines the interfaces that deal with creating new HTTP
headers. Through this object the JSP programmer can add new cookies or date
stamps, HTTP status codes, etc.

The out Object:
The out implicit object is an instance of a javax.servlet.jsp.JspWriter object and is
used to send content in a response.

The initial JspWriter object is instantiated differently depending on whether the
page is buffered or not. Buffering can be easily turned off by using the buffered =
'false' attribute of the page directive.

The JspWriter object contains most of the same methods as the java.io.PrintWriter
class. However, JspWriter has some additional methods designed to deal with
buffering. Unlike the PrintWriter object, JspWriter throws IOExceptions.

The following table lists out the important methods that we will use to write
boolean char, int, double, object, String, etc.

 S.No.   Method & Description

         out.print(dataType dt)
 1
         Print a data type value

Brunda P,Don Bosco, CTA​   ​       ​   ​     ​      ​     ​      ​      ​     35
```

## Page 36

```text
JAVA

         out.println(dataType dt)
 2       Print a data type value then terminate the line with a new line
         character.

         out.flush()
 3
         Flush the stream.

The session Object:
The session object is an instance of javax.servlet.http.HttpSession and behaves
exactly the same way that session objects behave under Java Servlets.

The session object is used to track client sessions between client requests. The
application Object

The application object is a direct wrapper around the ServletContext object for the
generated Servlet and in reality an instance of a javax.servlet.ServletContext
object.

This object is a representation of the JSP page through its entire lifecycle. This
object is created when the JSP page is initialized and will be removed when the
JSP page is removed by the jspDestroy() method.

By adding an attribute to the application, you can ensure that all JSP files that
make up your web application have access to it.

The config Object:
The config object is an instantiation of javax.servlet.ServletConfig and is a direct
wrapper around the ServletConfig object for the generated servlet.

This object allows the JSP programmer access to the Servlet or JSP engine
initialization parameters such as the paths or file locations etc.

The following config method is the only one you might ever use, and its usage is
trivial −

config.getServletName();

Brunda P,Don Bosco, CTA​   ​    ​     ​      ​     ​      ​     ​      ​     36
```

## Page 37

```text
JAVA

This returns the servlet name, which is the string contained in the <servlet-name>
element defined in the WEB-INF\web.xml file.

The pageContext Object:
The pageContext object is an instance of a javax.servlet.jsp.PageContext object.
The pageContext object is used to represent the entire JSP page.

This object is intended as a means to access information about the page while
avoiding most of the implementation details.

This object stores references to the request and response objects for each request.
The application, config, session, and out objects are derived by accessing attributes
of this object.

The pageContext object also contains information about the directives issued to the
JSP page, including the buffering information, the errorPageURL, and page scope.

The PageContext class defines several fields, including PAGE_SCOPE,
REQUEST_SCOPE, SESSION_SCOPE, and APPLICATION_SCOPE, which
identify the four scopes. It also supports more than 40 methods, about half of
which are inherited from the javax.servlet.jsp.JspContext class.

One of the important methods is removeAttribute. This method accepts either one
or two arguments. For example, pageContext.removeAttribute ("attrName")
removes the attribute from all scopes, while the following code only removes it
from the page scope −

pageContext.removeAttribute("attrName", PAGE_SCOPE);

The page Object:
This object is an actual reference to the instance of the page. It can be thought of as
an object that represents the entire JSP page.

The page object is really a direct synonym for this object.

The exception Object:

Brunda P,Don Bosco, CTA​   ​     ​      ​     ​      ​        ​   ​      ​      37
```

## Page 38

```text
JAVA

The exception object is a wrapper containing the exception thrown from the
previous page. It is typically used to generate an appropriate response to the error
condition.

including HTML content within a JavaServer Page (JSP) is a common practice for
reusing static content or structuring web pages. There are two primary methods for
achieving this:

1. JSP Include Directive (<%@ include file="filename" %>)

This directive performs a static inclusion, meaning the content of the specified file
is inserted directly into the JSP at translation time (when the JSP is compiled into a
servlet). This is suitable for content that does not change dynamically and is
intended to be a fixed part of the page, such as headers, footers, or navigation
menus.
Code

<%@ include file="header.html" %>

<h1>Welcome to my page!</h1>

<p>This is the main content.</p>

<%@ include file="footer.html" %>

2. JSP Include Action (<jsp:include page="filename" />)

This action performs a dynamic inclusion, meaning the content of the specified
page is included at request time (when the JSP is executed by the server). The
included page is processed independently and its output is then incorporated into
the current JSP. This method is useful for including dynamic content or
components that might change based on user interaction or other factors.
Code

<jsp:include page="dynamic_menu.jsp" />

Brunda P,Don Bosco, CTA​   ​     ​     ​      ​     ​      ​      ​     ​      38
```

## Page 39

```text
JAVA

<h2>Product List</h2>

<ul>

 <li>Item A</li>

 <li>Item B</li>

</ul>

<jsp:include page="advertisement.html" />

Key Differences and Considerations:

   ●​ Processing Time: The include directive occurs at translation time, while the
        include action occurs at request time.
   ●​ Dynamic Content: The include action is more suitable for including dynamic
        content, as the included page is processed separately.
   ●​ Error Handling: Errors in files included via the directive can halt the
        translation of the main JSP, while errors in files included via the action are
        handled independently.
   ●​ Resource Type: The include directive can include any static resource
        (HTML, CSS, etc.), while the include action primarily includes other JSP
        files or servlets.

JDBC - Introduction:

What is JDBC?
JDBC stands for Java Database Connectivity, which is a standard Java API for
database-independent connectivity between the Java programming language and a
wide range of databases.

The JDBC library includes APIs for each of the tasks mentioned below that are
commonly associated with database usage.

Brunda P,Don Bosco, CTA​     ​    ​     ​        ​   ​      ​     ​      ​     39
```

## Page 40

```text
JAVA

   ➢​Making a connection to a database.
   ➢​Creating SQL or MySQL statements.
   ➢​Executing SQL or MySQL queries in the database.
   ➢​Viewing & Modifying the resulting records.

Fundamentally, JDBC is a specification that provides a complete set of interfaces
that allows for portable access to an underlying database. Java can be used to write
different types of executables, such as −

   ➢​Java Applications
   ➢​Java Applets
   ➢​Java Servlets
   ➢​Java ServerPages (JSPs)
   ➢​Enterprise JavaBeans (EJBs).

All of these different executables are able to use a JDBC driver to access a
database, and take advantage of the stored data.

JDBC provides the same capabilities as ODBC, allowing Java programs to contain
database-independent code.

Pre-Requisite
Before moving further, you need to have a good understanding of the following
two subjects −

   ​   Core JAVA Programming
   ​   SQL and MYSQL Database

JDBC Architecture
The JDBC API supports both two-tier and three-tier processing models for
database access but in general, JDBC Architecture consists of two layers −

   ​   JDBC API − This provides the application-to-JDBC Manager connection.
   ​   JDBC Driver API − This supports the JDBC Manager-to-Driver Connection.

Brunda P,Don Bosco, CTA​   ​    ​     ​      ​     ​      ​     ​      ​     40
```

## Page 41

```text
JAVA

The JDBC API uses a driver manager and database-specific drivers to provide
transparent connectivity to heterogeneous databases.

The JDBC driver manager ensures that the correct driver is used to access each
data source. The driver manager is capable of supporting multiple concurrent
drivers connected to multiple heterogeneous databases.

Following is the architectural diagram, which shows the location of the driver
manager with respect to the JDBC drivers and the Java application −

Common JDBC Components
The JDBC API provides the following interfaces and classes −

   ​   DriverManager − This class manages a list of database drivers. Matches
       connection requests from the java application with the proper database
       driver using communication sub protocol. The first driver that recognizes a
       certain subprotocol under JDBC will be used to establish a database
       Connection.
   ​
   ​   Driver − This interface handles the communications with the database
       server. You will interact directly with Driver objects very rarely. Instead, you
       use DriverManager objects, which manages objects of this type. It also
       abstracts the details associated with working with Driver objects.

Brunda P,Don Bosco, CTA​   ​     ​      ​      ​     ​      ​      ​     ​      41
```

**Figure(s) on this page:** JDBC architecture: Java Application → JDBC API → JDBC Driver Manager → three JDBC Drivers → Oracle, SQL Server, ODBC Data Source.

## Page 42

```text
JAVA

   ​   Connection − This interface with all methods for contacting a database. The
       connection object represents communication context, i.e., all communication
       with the database is through connection object only.
   ​
   ​   Statement − You use objects created from this interface to submit the SQL
       statements to the database. Some derived interfaces accept parameters in
       addition to executing stored procedures.
   ​
   ​   ResultSet − These objects hold data retrieved from a database after you
       execute an SQL query using Statement objects. It acts as an iterator to allow
       you to move through its data.
   ​
   ​   SQLException − This class handles any errors that occur in a database
       application.

The JDBC 4.0 Packages
The java.sql and javax.sql are the primary packages for JDBC 4.0. This is the latest
JDBC version at the time of writing this tutorial. It offers the main classes for
interacting with your data sources.

The new features in these packages include changes in the following areas −

   ➢​Automatic database driver loading.
   ➢​Exception handling improvements.
   ➢​Enhanced BLOB/CLOB functionality.
   ➢​Connection and statement interface enhancements.
   ➢​National character set support.
   ➢​SQL ROWID access.
   ➢​SQL 2003 XML data type support.
   ➢​Annotations.

Brunda P,Don Bosco, CTA​   ​    ​      ​     ​     ​      ​     ​      ​      42
```

