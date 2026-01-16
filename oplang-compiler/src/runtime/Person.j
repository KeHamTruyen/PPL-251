.source Person.java
.class public Person
.super java/lang/Object
.field age I
.field height F
.field active Z

.method public <init>()V
.var 0 is this LPerson; from Label0 to Label1
Label0:
	aload_0
	invokespecial java/lang/Object/<init>()V
	aload_0
	bipush 25
	putfield Person/age I
	aload_0
	ldc 175.5000
	putfield Person/height F
	aload_0
	iconst_1
	putfield Person/active Z
	return
Label1:
.limit stack 3
.limit locals 1
.end method

.method public static main([Ljava/lang/String;)V
.var 0 is args [Ljava/lang/String; from Label0 to Label1
Label0:
	invokestatic Main/main()V
	return
Label1:
.limit stack 0
.limit locals 1
.end method
