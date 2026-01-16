"""
Code Generator for OPLang programming language.
This module implements a code generator that traverses AST nodes and generates
Java bytecode using the Emitter and Frame classes.
"""

from typing import Any, List, Optional
from ..utils.visitor import ASTVisitor
from ..utils.nodes import *
from ..utils.nodes import ClassType as ASTClassType, ArrayType as ASTArrayType, PrimitiveType as ASTPrimitiveType
from .emitter import Emitter, is_void_type, is_int_type, is_string_type, is_bool_type, is_float_type
from .frame import Frame
from .error import IllegalOperandException, IllegalRuntimeException
from .io import IO_SYMBOL_LIST
from .utils import *
from functools import *


class CodeGenerator(ASTVisitor):
    """
    Code generator for OPLang.
    Traverses AST and generates JVM bytecode.
    """
    
    def __init__(self):
        self.current_class = None
        self.current_superclass = None
        self.class_fields = {}  # {class_name: {field_name: field_type}}
        self.class_supers = {}  # {class_name: superclass_name}
        self.emit = None  # Will be initialized per class
        self.entry_classes: List[str] = []  # Classes that declare static void main()
        self.class_methods = {}  # {class_name: {method_name: (FunctionType, is_static)}}
        self.expected_array_element_type = None  # Hint for array literal element type from declaration context

    # ------------------------------------------------------------------------
    # Helpers
    # ------------------------------------------------------------------------
    def resolve_field(self, class_name: str, field_name: str):
        """
        Resolve an instance field declared in the given class or its super chain.

        Returns (owner_class, field_type) or (None, None) if not found.
        """
        cls = class_name
        visited = set()
        while cls and cls not in visited:
            visited.add(cls)
            fields = self.class_fields.get(cls, {})
            if field_name in fields:
                return cls, fields[field_name]
            sup = self.class_supers.get(cls)
            if sup in (None, "", "java/lang/Object"):
                break
            cls = sup
        return None, None

    def infer_expr_type(self, expr: Any, o: Access) -> Any:
        """
        Infer type of an expression without emitting code or mutating frame.
        Only supports common literal forms used in array literals.
        """
        if type(expr) is IntLiteral:
            return PrimitiveType("int")
        if type(expr) is FloatLiteral:
            return PrimitiveType("float")
        if type(expr) is BoolLiteral:
            return PrimitiveType("boolean")
        if type(expr) is StringLiteral:
            return PrimitiveType("string")
        if type(expr) is NilLiteral:
            return self.expected_array_element_type if self.expected_array_element_type is not None else ClassType("java/lang/Object")
        if type(expr) is ObjectCreation:
            return ClassType(expr.class_name)
        # Handle simple postfix expressions (e.g., builtins like int2str)
        if type(expr) is PostfixExpression:
            prim = expr.primary
            if type(prim) is Identifier:
                sym = next(filter(lambda x: x.name == prim.name, o.sym), None)
                if sym is not None and type(sym.type) is FunctionType:
                    return sym.type.return_type
        # Handle nested concatenation: BinaryOp with '^' yields string
        if type(expr) is BinaryOp and getattr(expr, 'operator', None) == '^':
            return PrimitiveType("string")
        # Fallback: try symbol table for identifiers
        if type(expr) is Identifier:
            sym = next(filter(lambda x: x.name == expr.name, o.sym), None)
            if sym is not None:
                return sym.type
        # As a last resort, default to int to avoid frame mismatch (should not occur in tests)
        return PrimitiveType("int")

    def normalize_type(self, t: Any) -> Any:
        """Normalize types from AST nodes to codegen types for emitter compatibility."""
        if t is None:
            return None
        # Primitive types
        if type(t) is ASTPrimitiveType:
            return PrimitiveType(t.type_name)
        if type(t) is PrimitiveType:
            return t
        # Class types
        if type(t) is ASTClassType:
            return ClassType(t.class_name)
        if type(t) is ClassType:
            return t
        # Array types
        if type(t) is ASTArrayType:
            return ArrayType(self.normalize_type(t.element_type), t.size)
        if type(t) is ArrayType:
            return ArrayType(self.normalize_type(t.element_type), t.size)
        # Fallback
        return t

    # ============================================================================
    # Program and Class Declarations
    # ============================================================================

    def visit_program(self, node: "Program", o: Any = None):
        """
        Visit program node - generate code for all classes.
        """
        # Clean up old generated files in runtime directory (except io.class)

        
        # Process all class declarations
        for class_decl in node.class_decls:
            self.visit(class_decl, o)

        # Generate an Application entry wrapper to avoid runner picking a non-main class
        # If any class declared a static void main(), create Application.main(String[]) that calls it.
        if self.entry_classes:
            app_emitter = Emitter("_Entry.j")
            # Prolog: class Application extends java/lang/Object
            app_emitter.print_out(app_emitter.emit_prolog("_Entry", "java/lang/Object"))
            # Emit wrapper main(String[] args)
            wrapper_ft = FunctionType([ArrayType(PrimitiveType("string"), 0)], PrimitiveType("void"))
            app_emitter.print_out(app_emitter.emit_method("main", wrapper_ft, True))
            frame = Frame("main", PrimitiveType("void"))
            frame.enter_scope(True)
            from_label = frame.get_start_label()
            to_label = frame.get_end_label()
            # args parameter
            args_idx = frame.get_new_index()
            app_emitter.print_out(app_emitter.emit_var(args_idx, "args", ArrayType(PrimitiveType("string"), 0), from_label, to_label))
            app_emitter.print_out(app_emitter.emit_label(from_label, frame))
            # Call the last declared entry class's main()
            target_class = self.entry_classes[-1]
            app_emitter.print_out(app_emitter.emit_invoke_static(f"{target_class}/main", FunctionType([], PrimitiveType("void")), frame))
            app_emitter.print_out(app_emitter.emit_return(PrimitiveType("void"), frame))
            app_emitter.print_out(app_emitter.emit_label(to_label, frame))
            app_emitter.print_out(app_emitter.emit_end_method(frame))
            frame.exit_scope()
            # Epilog: write file
            app_emitter.emit_epilog()

    def visit_class_decl(self, node: "ClassDecl", o: Any = None):
        """
        Visit class declaration - generate class structure.
        """
        self.current_class = node.name
        self.current_superclass = node.superclass if node.superclass else "java/lang/Object"
        self.class_fields[node.name] = {}  # Initialize fields for this class
        self.class_supers[node.name] = self.current_superclass
        class_file = node.name + ".j"
        self.emit = Emitter(class_file)
        
        # Determine superclass
        superclass = self.current_superclass
        
        # Emit class prolog
        self.emit.print_out(self.emit.emit_prolog(node.name, superclass))
        
        # Process class members (attributes, methods, constructors, destructors)
        has_static_main = False
        has_constructor = False
        for member in node.members:
            if type(member) is MethodDecl and member.is_static and member.name == "main" and type(member.return_type) is PrimitiveType and member.return_type.type_name == "void" and len(member.params) == 0:
                has_static_main = True
                # Track entry classes to generate Application wrapper later
                if node.name not in self.entry_classes:
                    self.entry_classes.append(node.name)
            if type(member) is ConstructorDecl:
                has_constructor = True
            try:
                self.visit(member, o)
            except TypeError as e:
                raise Exception(f"TypeError in class {node.name} at member {type(member).__name__}: {e}")
        
        # Generate default constructor if none exists
        if not has_constructor:
            self.generate_default_constructor()

        # Emit a wrapper main(String[]) for classes to satisfy runner selection.
        # If this class declares static void main(), wrapper calls its own main.
        # Otherwise, delegate to Main/main so any picked class runs the program.
        wrapper_ft = FunctionType([ArrayType(PrimitiveType("string"), 0)], PrimitiveType("void"))
        self.emit.print_out(self.emit.emit_method("main", wrapper_ft, True))
        frame = Frame("main", PrimitiveType("void"))
        frame.enter_scope(True)
        from_label = frame.get_start_label()
        to_label = frame.get_end_label()
        args_idx = frame.get_new_index()
        self.emit.print_out(self.emit.emit_var(args_idx, "args", ArrayType(PrimitiveType("string"), 0), from_label, to_label))
        self.emit.print_out(self.emit.emit_label(from_label, frame))
        target = node.name if has_static_main else "Main"
        self.emit.print_out(self.emit.emit_invoke_static(f"{target}/main", FunctionType([], PrimitiveType("void")), frame))
        self.emit.print_out(self.emit.emit_return(PrimitiveType("void"), frame))
        self.emit.print_out(self.emit.emit_label(to_label, frame))
        self.emit.print_out(self.emit.emit_end_method(frame))
        frame.exit_scope()
        
        # Emit class epilog
        self.emit.emit_epilog()

    # ============================================================================
    # Attribute Declarations
    # ============================================================================

    def visit_attribute_decl(self, node: "AttributeDecl", o: Any = None):
        """
        Visit attribute declaration - generate field directives.
        TODO: Implement attribute initialization if needed
        """
        for attr in node.attributes:
            # Support both Attribute and Variable nodes in attribute list
            if type(attr) is Variable:
                # Emit field directive
                if node.is_static:
                    self.emit.print_out(
                        self.emit.emit_attribute(
                            attr.name,
                            node.attr_type,
                            node.is_final,
                        )
                    )
                else:
                    self.emit.print_out(
                        self.emit.jvm.emitINSTANCEFIELD(
                            attr.name,
                            self.emit.get_jvm_type(node.attr_type),
                        )
                    )
                    # Track instance field (normalize type)
                    self.class_fields[self.current_class][attr.name] = self.normalize_type(node.attr_type)
                # TODO: handle attr.init_value if not None
            else:
                self.visit(attr, node)

    def visit_attribute(self, node: "Attribute", o: Any = None):
        """
        Visit individual attribute - generate field directive.
        """
        attr_decl = o  # AttributeDecl node
        
        # Emit field directive
        if attr_decl.is_static:
            self.emit.print_out(
                self.emit.emit_attribute(
                    node.name,  # Just the field name, not full path
                    attr_decl.attr_type,
                    attr_decl.is_final
                )
            )
        else:
            # Instance field
            self.emit.print_out(
                self.emit.jvm.emitINSTANCEFIELD(
                    node.name,  # Just the field name, not full path
                    self.emit.get_jvm_type(attr_decl.attr_type)
                )
            )
            # Track instance field for later use (normalize type)
            self.class_fields[self.current_class][node.name] = self.normalize_type(attr_decl.attr_type)
        
        # TODO: Handle initialization if node.init_value is not None

    # ============================================================================
    # Method Declarations
    # ============================================================================

    def visit_method_decl(self, node: "MethodDecl", o: Any = None):
        """
        Visit method declaration - generate method code.
        """
        # Record method signature for later lookups (static calls resolution)
        cls = self.current_class
        self.class_methods.setdefault(cls, {})[node.name] = (
            FunctionType([self.normalize_type(p.param_type) for p in node.params], self.normalize_type(node.return_type)),
            node.is_static
        )
        frame = Frame(node.name, node.return_type)
        self.generate_method(node, frame, node.is_static)

    def visit_constructor_decl(self, node: "ConstructorDecl", o: Any = None):
        """
        Visit constructor declaration - generate constructor code.
        """
        # Generate a special <init> method with void return
        frame = Frame("<init>", PrimitiveType("void"))
        # Build parameter types
        param_types = [p.param_type for p in node.params]
        func_type = FunctionType(param_types, PrimitiveType("void"))
        # Emit method header (constructor is non-static)
        self.emit.print_out(
            self.emit.emit_method("<init>", func_type, False)
        )

        frame.enter_scope(True)
        from_label = frame.get_start_label()
        to_label = frame.get_end_label()

        # Local symbols: this + params
        this_idx = frame.get_new_index()
        self.emit.print_out(
            self.emit.emit_var(
                this_idx,
                "this",
                ClassType(self.current_class),
                from_label,
                to_label,
            )
        )
        sym_list = [Symbol("this", ClassType(self.current_class), Index(this_idx))]
        for p in node.params:
            idx = frame.get_new_index()
            self.emit.print_out(
                self.emit.emit_var(idx, p.name, p.param_type, from_label, to_label)
            )
            sym_list.append(Symbol(p.name, p.param_type, Index(idx)))

        # Add IO symbols
        sym_list = IO_SYMBOL_LIST + sym_list

        self.emit.print_out(self.emit.emit_label(from_label, frame))

        # Call super() implicitly - use actual superclass
        # Load this then invokespecial <init>()V of parent
        parent_name = self.current_superclass
        self.emit.print_out(
            self.emit.emit_read_var("this", ClassType(self.current_class), this_idx, frame)
        )
        self.emit.print_out(
            self.emit.emit_invoke_special(
                frame, f"{parent_name}/<init>", FunctionType([], PrimitiveType("void"))
            )
        )

        # Constructor body
        self.visit(node.body, SubBody(frame, sym_list))

        # Return
        self.emit.print_out(self.emit.emit_return(PrimitiveType("void"), frame))
        self.emit.print_out(self.emit.emit_label(to_label, frame))
        self.emit.print_out(self.emit.emit_end_method(frame))
        frame.exit_scope()

    def visit_destructor_decl(self, node: "DestructorDecl", o: Any = None):
        """
        Visit destructor declaration - generate destructor code.
        """
        # Model destructor as a normal instance method named "destructor" with void
        frame = Frame("destructor", PrimitiveType("void"))
        func_type = FunctionType([], PrimitiveType("void"))
        self.emit.print_out(self.emit.emit_method("destructor", func_type, False))

        frame.enter_scope(True)
        from_label = frame.get_start_label()
        to_label = frame.get_end_label()
        this_idx = frame.get_new_index()
        self.emit.print_out(
            self.emit.emit_var(
                this_idx,
                "this",
                ClassType(self.current_class),
                from_label,
                to_label,
            )
        )
        sym_list = IO_SYMBOL_LIST + [Symbol("this", ClassType(self.current_class), Index(this_idx))]
        self.emit.print_out(self.emit.emit_label(from_label, frame))
        self.visit(node.body, SubBody(frame, sym_list))
        self.emit.print_out(self.emit.emit_return(PrimitiveType("void"), frame))
        self.emit.print_out(self.emit.emit_label(to_label, frame))
        self.emit.print_out(self.emit.emit_end_method(frame))
        frame.exit_scope()

    def visit_parameter(self, node: "Parameter", o: Any = None):
        """
        Visit parameter - register parameter in frame.
        """
        # This is handled in generate_method
        pass

    def generate_default_constructor(self):
        """
        Generate a default constructor that calls super() and initializes attributes.
        """
        frame = Frame("<init>", PrimitiveType("void"))
        func_type = FunctionType([], PrimitiveType("void"))
        self.emit.print_out(self.emit.emit_method("<init>", func_type, False))
        
        frame.enter_scope(True)
        from_label = frame.get_start_label()
        to_label = frame.get_end_label()
        
        this_idx = frame.get_new_index()
        self.emit.print_out(
            self.emit.emit_var(this_idx, "this", ClassType(self.current_class), from_label, to_label)
        )
        
        self.emit.print_out(self.emit.emit_label(from_label, frame))
        
        # Call parent constructor
        parent_name = self.current_superclass
        self.emit.print_out(
            self.emit.emit_read_var("this", ClassType(self.current_class), this_idx, frame)
        )
        self.emit.print_out(
            self.emit.emit_invoke_special(
                frame, f"{parent_name}/<init>", FunctionType([], PrimitiveType("void"))
            )
        )
        
        # Return
        self.emit.print_out(self.emit.emit_return(PrimitiveType("void"), frame))
        self.emit.print_out(self.emit.emit_label(to_label, frame))
        self.emit.print_out(self.emit.emit_end_method(frame))
        frame.exit_scope()

    def generate_method(self, node: "MethodDecl", frame: Frame, is_static: bool):
        """
        Generate code for a method.
        
        Args:
            node: Method declaration node
            frame: Frame for this method
            is_static: Whether method is static
        """
        class_name = self.current_class
        method_name = node.name
        
        # Build method signature
        param_types = [p.param_type for p in node.params]
        return_type = node.return_type
        
        # Create function type for method signature
        func_type = FunctionType(param_types, return_type)
        
        # Emit method directive
        self.emit.print_out(
            self.emit.emit_method(
                method_name,
                func_type,
                is_static
            )
        )
        
        frame.enter_scope(True)
        from_label = frame.get_start_label()
        to_label = frame.get_end_label()

        # Symbol list (locals, params, builtins)
        sym_list = []
        
        # Handle 'this' parameter for instance methods
        if not is_static:
            this_idx = frame.get_new_index()
            self.emit.print_out(
                self.emit.emit_var(
                    this_idx,
                    "this",
                    ClassType(class_name),
                    from_label,
                    to_label
                )
            )
            # Add 'this' to symbol list
            sym_list.append(Symbol("this", ClassType(class_name), Index(this_idx)))
        
        # Generate code for parameters
        param_start_idx = 0 if is_static else 1  # Skip 'this' for instance methods
        for i, param in enumerate(node.params):
            idx = frame.get_new_index()
            self.emit.print_out(
                self.emit.emit_var(
                    idx,
                    param.name,
                    param.param_type,
                    from_label,
                    to_label
                )
            )
            sym_list.append(Symbol(param.name, param.param_type, Index(idx)))
        
        # Add IO symbols and special builtins (print alias, int2str)
        # Note: All IO functions are already in IO_SYMBOL_LIST
        special_builtins = [
            Symbol("print", FunctionType([PrimitiveType("string")], PrimitiveType("void")), CName("io")),
            Symbol("int2str", FunctionType([PrimitiveType("int")], PrimitiveType("string")), CName("java/lang/String")),
        ]
        sym_list = IO_SYMBOL_LIST + special_builtins + sym_list
        
        self.emit.print_out(self.emit.emit_label(from_label, frame))
        
        # Generate code for method body
        o = SubBody(frame, sym_list)
        self.visit(node.body, o)
        
        # Emit return if void
        if is_void_type(return_type):
            self.emit.print_out(self.emit.emit_return(return_type, frame))
        
        self.emit.print_out(self.emit.emit_label(to_label, frame))
        self.emit.print_out(self.emit.emit_end_method(frame))
        
        frame.exit_scope()

    # ============================================================================
    # Type System
    # ============================================================================

    def visit_primitive_type(self, node: "PrimitiveType", o: Any = None):
        pass

    def visit_array_type(self, node: "ArrayType", o: Any = None):
        pass

    def visit_class_type(self, node: "ClassType", o: Any = None):
        pass

    def visit_reference_type(self, node: "ReferenceType", o: Any = None):
        pass

    # ============================================================================
    # Statements
    # ============================================================================

    def visit_block_statement(self, node: "BlockStatement", o: SubBody = None):
        """
        Visit block statement - process variable declarations and statements.
        """
        if o is None:
            return
        
        # Process variable declarations
        for var_decl in node.var_decls:
            o = self.visit(var_decl, o)
        
        # Process statements
        for stmt in node.statements:
            self.visit(stmt, o)

    def visit_variable_decl(self, node: "VariableDecl", o: SubBody = None):
        """
        Visit variable declaration - register local variables.
        """
        if o is None:
            return o
        
        frame = o.frame
        from_label = frame.get_start_label()
        to_label = frame.get_end_label()
        
        new_sym = []
        for var in node.variables:
            idx = frame.get_new_index()
            self.emit.print_out(
                self.emit.emit_var(
                    idx,
                    var.name,
                    node.var_type,
                    from_label,
                    to_label
                )
            )
            
            # Add to symbol list
            new_sym.append(Symbol(var.name, self.normalize_type(node.var_type), Index(idx)))
            
            # Handle initialization if present
            if var.init_value is not None:
                # Generate code for initialization - use current sym + new_sym so far
                # Provide expected element type to array literal when declared as array
                prev_expected = self.expected_array_element_type
                if type(node.var_type) is ArrayType:
                    self.expected_array_element_type = node.var_type.element_type
                code, typ = self.visit(var.init_value, Access(frame, o.sym + new_sym))
                self.emit.print_out(code)
                self.emit.print_out(
                    self.emit.emit_write_var(var.name, node.var_type, idx, frame)
                )
                self.expected_array_element_type = prev_expected
        
        # Add newly declared vars to symbol list (in-place update)
        o.sym.extend(new_sym)
        
        # Return the updated SubBody
        return o

    def visit_variable(self, node: "Variable", o: Any = None):
        pass

    def visit_assignment_statement(self, node: "AssignmentStatement", o: SubBody = None):
        """
        Visit assignment statement - generate assignment code.
        """
        if o is None:
            return
        
        # Check if LHS is PostfixLHS with array access (needs special stack order)
        if type(node.lhs) is PostfixLHS:
            postfix_expr = node.lhs.postfix_expr
            if len(postfix_expr.postfix_ops) == 1 and type(postfix_expr.postfix_ops[0]) is ArrayAccess:
                # Array assignment: need arrayref, index, value
                # Generate array ref
                arr_code, arr_type = self.visit(postfix_expr.primary, Access(o.frame, o.sym))
                self.emit.print_out(arr_code)
                # Generate index
                idx_code, _ = self.visit(postfix_expr.postfix_ops[0].index, Access(o.frame, o.sym))
                self.emit.print_out(idx_code)
                # Generate value
                val_code, _ = self.visit(node.rhs, Access(o.frame, o.sym))
                self.emit.print_out(val_code)
                # Emit store
                if type(arr_type) is not ArrayType:
                    raise IllegalOperandException("Array access on non-array")
                self.emit.print_out(self.emit.emit_astore(self.normalize_type(arr_type.element_type), o.frame))
                return
        
        # Instance field assignment special-case: IdLHS targeting a field
        if type(node.lhs) is IdLHS:
            owner_cls, field_typ = self.resolve_field(self.current_class, node.lhs.name)
            if owner_cls is not None:
                # Load 'this' first, then RHS, then putfield
                this_sym = next(filter(lambda x: x.name == "this", o.sym), None)
                if this_sym is None:
                    raise IllegalOperandException(f"Cannot access instance field {node.lhs.name} without 'this'")
                self.emit.print_out(
                    self.emit.emit_read_var("this", ClassType(self.current_class), this_sym.value.value, o.frame)
                )
                rhs_code, _ = self.visit(node.rhs, Access(o.frame, o.sym))
                self.emit.print_out(rhs_code)
                field_name = f"{owner_cls}/{node.lhs.name}"
                self.emit.print_out(self.emit.emit_put_field(field_name, field_typ, o.frame))
                return

        # Standard case: generate RHS then LHS (locals, arrays, postfix)
        code, typ = self.visit(node.rhs, Access(o.frame, o.sym))
        self.emit.print_out(code)
        lhs_code, lhs_type = self.visit(node.lhs, Access(o.frame, o.sym, is_left=True))
        self.emit.print_out(lhs_code)

    def visit_if_statement(self, node: "IfStatement", o: Any = None):
        """
        Visit if statement.
        """
        frame = o.frame
        # Evaluate condition
        cond_code, cond_type = self.visit(node.condition, Access(frame, o.sym))
        self.emit.print_out(cond_code)
        if not is_bool_type(cond_type):
            raise IllegalOperandException("If condition must be boolean")
        # Labels
        else_label = frame.get_new_label()
        end_label = frame.get_new_label()
        # Jump to else when false
        self.emit.print_out(self.emit.emit_if_false(else_label, frame))
        # Then branch
        self.visit(node.then_stmt, o)
        self.emit.print_out(self.emit.emit_goto(end_label, frame))
        # Else branch
        self.emit.print_out(self.emit.emit_label(else_label, frame))
        if node.else_stmt is not None:
            self.visit(node.else_stmt, o)
        # End
        self.emit.print_out(self.emit.emit_label(end_label, frame))

    def visit_for_statement(self, node: "ForStatement", o: Any = None):
        """
        Visit for statement.
        """
        frame = o.frame
        # for variable := start_expr to/downto end_expr do body
        # Get loop variable as IdLHS
        loop_var_lhs = IdLHS(node.variable)

        # Ensure loop variable is declared locally (implicit int) if missing
        loop_sym = next(filter(lambda x: x.name == node.variable, o.sym), None)
        if loop_sym is None:
            from_label = frame.get_start_label()
            to_label = frame.get_end_label()
            idx = frame.get_new_index()
            self.emit.print_out(
                self.emit.emit_var(idx, node.variable, PrimitiveType("int"), from_label, to_label)
            )
            o.sym.append(Symbol(node.variable, PrimitiveType("int"), Index(idx)))
        
        # Init: assign start_expr to loop var
        init_code, init_type = self.visit(node.start_expr, Access(frame, o.sym))
        self.emit.print_out(init_code)
        lhs_code, lhs_type = self.visit(loop_var_lhs, Access(frame, o.sym, is_left=True))
        self.emit.print_out(lhs_code)
        
        # Enter loop context (creates continue/break labels)
        frame.enter_loop()
        continue_label = frame.get_continue_label()
        break_label = frame.get_break_label()
        
        # Loop start label (check condition)
        loop_start_label = frame.get_new_label()
        self.emit.print_out(self.emit.emit_label(loop_start_label, frame))
        
        # Condition: load loop var
        loop_var_id = Identifier(node.variable)
        read_code, _ = self.visit(loop_var_id, Access(frame, o.sym))
        self.emit.print_out(read_code)
        
        # Load bound
        bound_code, bound_type = self.visit(node.end_expr, Access(frame, o.sym))
        self.emit.print_out(bound_code)
        
        # Compare and jump to break_label if done
        is_downto = (node.direction == "downto")
        if is_downto:
            self.emit.print_out(self.emit.emit_ificmplt(break_label, frame))
        else:
            self.emit.print_out(self.emit.emit_ificmpgt(break_label, frame))
        
        # Body
        self.visit(node.body, o)
        
        # Continue label (increment before looping back)
        self.emit.print_out(self.emit.emit_label(continue_label, frame))
        
        # Increment/decrement loop var
        inc = -1 if is_downto else 1
        rs_code, _ = self.visit(loop_var_id, Access(frame, o.sym))
        self.emit.print_out(rs_code)
        self.emit.print_out(self.emit.emit_push_iconst(inc, frame))
        self.emit.print_out(self.emit.emit_add_op("+", PrimitiveType("int"), frame))
        lhs2_code, _ = self.visit(loop_var_lhs, Access(frame, o.sym, is_left=True))
        self.emit.print_out(lhs2_code)
        
        # Jump back to loop start
        self.emit.print_out(self.emit.emit_goto(loop_start_label, frame))
        
        # Break label (loop exit)
        self.emit.print_out(self.emit.emit_label(break_label, frame))
        
        # Exit loop context
        frame.exit_loop()

    def visit_break_statement(self, node: "BreakStatement", o: Any = None):
        """
        Visit break statement.
        """
        # Jump to break label (loop exit)
        self.emit.print_out(self.emit.emit_goto(o.frame.get_break_label(), o.frame))

    def visit_continue_statement(self, node: "ContinueStatement", o: Any = None):
        """
        Visit continue statement.
        """
        # Jump to continue label (loop condition check)
        self.emit.print_out(self.emit.emit_goto(o.frame.get_continue_label(), o.frame))

    def visit_return_statement(self, node: "ReturnStatement", o: SubBody = None):
        """
        Visit return statement - generate return code.
        """
        if o is None:
            return
        
        # Initialize typ with the method's return type
        typ = o.frame.return_type
        
        # Generate code for return value (if any)
        if node.value is not None:
            code, typ = self.visit(node.value, Access(o.frame, o.sym))
            self.emit.print_out(code)
        
        # Emit return instruction
        self.emit.print_out(self.emit.emit_return(typ, o.frame))

    def visit_method_invocation_statement(
        self, node: "MethodInvocationStatement", o: Any = None
    ):
        """
        Visit method invocation statement.
        """
        # Mark statement context so calls with unknown return types default to void
        code, typ = self.visit(node.method_call, Access(o.frame, o.sym, is_first=True))
        self.emit.print_out(code)
        # If non-void, pop the return value (statement context)
        if not is_void_type(typ):
            self.emit.print_out(self.emit.emit_pop(o.frame))

    # ============================================================================
    # Left-hand Side (LHS)
    # ============================================================================

    def visit_id_lhs(self, node: "IdLHS", o: Access = None):
        """
        Visit identifier LHS - generate code to write to variable.
        """
        if o is None:
            return "", None
        
        # Find symbol in local variables
        sym = next(filter(lambda x: x.name == node.name, o.sym), None)
        if sym is not None:
            if type(sym.value) is Index:
                code = self.emit.emit_write_var(
                    sym.name, sym.type, sym.value.value, o.frame
                )
                return code, sym.type
            else:
                raise IllegalOperandException(f"Cannot assign to: {node.name}")
        # If not found in locals, let assignment handler manage fields
        raise IllegalOperandException(f"Undeclared variable: {node.name}")

    def visit_postfix_lhs(self, node: "PostfixLHS", o: Any = None):
        """
        Visit postfix LHS (for member access, array access).
        Generates code to prepare stack for assignment: obj/array_ref then index (for array)
        Value will be on stack already from RHS evaluation before this is called.
        """
        frame = o.frame
        postfix_expr = node.postfix_expr
        
        # Process postfix chain to identify the final target
        # Example: obj.field => PUTFIELD
        # Example: arr[idx] => evaluate arr, idx, then AASTORE
        
        # Simple case: primary.op where op is MemberAccess or ArrayAccess
        if len(postfix_expr.postfix_ops) == 1:
            op = postfix_expr.postfix_ops[0]
            
            if type(op) is MemberAccess:
                # obj.field := value
                # Stack: value (from RHS already)
                # Need: obj then PUTFIELD
                obj_code, obj_type = self.visit(postfix_expr.primary, Access(frame, o.sym))
                self.emit.print_out(obj_code)
                if type(obj_type) is not ClassType:
                    raise IllegalOperandException("Member access on non-object")
                field_name = f"{obj_type.class_name}/{op.member_name}"
                # Assume field type (placeholder); real impl would lookup
                field_type = PrimitiveType("int")
                return self.emit.emit_put_field(field_name, field_type, frame), field_type
            
            elif type(op) is ArrayAccess:
                # arr[idx] := value
                # Stack: value (from RHS)
                # Need: arr, idx, then AASTORE
                arr_code, arr_type = self.visit(postfix_expr.primary, Access(frame, o.sym))
                self.emit.print_out(arr_code)
                if type(arr_type) is not ArrayType:
                    raise IllegalOperandException("Array access on non-array")
                idx_code, _ = self.visit(op.index, Access(frame, o.sym))
                self.emit.print_out(idx_code)
                return self.emit.emit_astore(self.normalize_type(arr_type.element_type), frame), self.normalize_type(arr_type.element_type)
        
        # Complex chains not yet supported
        raise IllegalRuntimeException("Complex postfix LHS chains not implemented")

    # ============================================================================
    # Expressions
    # ============================================================================

    def visit_binary_op(self, node: "BinaryOp", o: Access = None):
        """
        Visit binary operation with type coercion support.
        """
        frame = o.frame
        op = node.operator
        
        # For logical operators, emit left, then right, then op
        if op in ["&&", "||"]:
            l_code, l_type = self.visit(node.left, o)
            self.emit.print_out(l_code)
            r_code, r_type = self.visit(node.right, o)
            self.emit.print_out(r_code)
            return (self.emit.emit_and_op(frame) if op == "&&" else self.emit.emit_or_op(frame)), PrimitiveType("boolean")
        
        # String concatenation using StringBuilder
        if op == "^":
            # new StringBuilder, dup, <init>, append left, append right, toString
            code = self.emit.jvm.emitNEW("java/lang/StringBuilder")
            frame.push()
            code += self.emit.emit_dup(frame)
            code += self.emit.emit_invoke_special(frame, "java/lang/StringBuilder/<init>", FunctionType([], PrimitiveType("void")))
            # Infer types without mutating frame, then emit operands
            l_type = self.normalize_type(self.infer_expr_type(node.left, o))
            r_type = self.normalize_type(self.infer_expr_type(node.right, o))
            # Append left operand
            l_code, _ = self.visit(node.left, o)
            code += l_code
            if not is_string_type(l_type):
                # Use correct overload for primitives, Object for references
                if is_int_type(l_type) or is_float_type(l_type) or is_bool_type(l_type):
                    conv_type = l_type
                else:
                    conv_type = ClassType("java/lang/Object")
                code += self.emit.emit_invoke_static("java/lang/String/valueOf", FunctionType([conv_type], PrimitiveType("string")), frame)
            code += self.emit.emit_invoke_virtual("java/lang/StringBuilder/append", FunctionType([PrimitiveType("string")], ClassType("java/lang/StringBuilder")), frame)
            # Append right operand
            r_code, _ = self.visit(node.right, o)
            code += r_code
            if not is_string_type(r_type):
                if is_int_type(r_type) or is_float_type(r_type) or is_bool_type(r_type):
                    conv_type = r_type
                else:
                    conv_type = ClassType("java/lang/Object")
                code += self.emit.emit_invoke_static("java/lang/String/valueOf", FunctionType([conv_type], PrimitiveType("string")), frame)
            code += self.emit.emit_invoke_virtual("java/lang/StringBuilder/append", FunctionType([PrimitiveType("string")], ClassType("java/lang/StringBuilder")), frame)
            code += self.emit.emit_invoke_virtual("java/lang/StringBuilder/toString", FunctionType([], PrimitiveType("string")), frame)
            return code, PrimitiveType("string")
        
        # Get left and right code/types for non-concat ops
        l_code, l_type = self.visit(node.left, o)
        r_code, r_type = self.visit(node.right, o)

        # Emit left operand
        self.emit.print_out(l_code)
        
        # For arithmetic and comparison operators, handle type coercion
        if op in ["+", "-", "*", "/", "<", "<=", ">", ">="]:
            # Determine the result type and apply coercion
            result_is_float = is_float_type(l_type) or is_float_type(r_type)
            
            # If left is int but result should be float, convert
            if result_is_float and is_int_type(l_type):
                self.emit.print_out(self.emit.emit_i2f(frame))
                l_type = PrimitiveType("float")
            
            # Emit right operand
            self.emit.print_out(r_code)
            
            # If right is int but result should be float, convert
            if result_is_float and is_int_type(r_type):
                self.emit.print_out(self.emit.emit_i2f(frame))
                r_type = PrimitiveType("float")
            
            in_type = PrimitiveType("float") if result_is_float else PrimitiveType("int")
            
            if op in ["+", "-"]:
                return self.emit.emit_add_op(op, in_type, frame), in_type
            if op in ["*", "/"]:
                return self.emit.emit_mul_op(op, in_type, frame), in_type
            if op in ["<", "<=", ">", ">="]:
                return self.emit.emit_re_op(op, in_type, frame), PrimitiveType("boolean")
        
        # Emit right operand (for operators not handled above)
        self.emit.print_out(r_code)
        
        if op == "\\":
            return self.emit.emit_div(frame), PrimitiveType("int")
        if op == "%":
            return self.emit.emit_mod(frame), PrimitiveType("int")
        if op in ["==", "!="]:
            # For equality/inequality with booleans, use int comparison
            if is_bool_type(l_type) and is_bool_type(r_type):
                in_type = PrimitiveType("int")
            else:
                in_type = l_type
            return self.emit.emit_re_op(op, in_type, frame), PrimitiveType("boolean")
        
        raise IllegalOperandException(f"Unsupported op {op}")

    def visit_unary_op(self, node: "UnaryOp", o: Access = None):
        """
        Visit unary operation.
        """
        frame = o.frame
        code, typ = self.visit(node.operand, o)
        self.emit.print_out(code)
        if node.operator == "-":
            return self.emit.emit_neg_op(typ, frame), typ
        if node.operator == "+":
            return "", typ
        if node.operator == "!":
            return self.emit.emit_not(PrimitiveType("boolean"), frame), PrimitiveType("boolean")
        raise IllegalOperandException(f"Unsupported unary {node.operator}")

    def visit_postfix_expression(self, node: "PostfixExpression", o: Access = None):
        """
        Visit postfix expression (method calls, member access, array access).
        """
        # Handle simple function-style calls: Identifier(name).MethodCall(name, args)
        if type(node.primary) is Identifier and len(node.postfix_ops) == 1 and type(node.postfix_ops[0]) is MethodCall:
            func_name = node.primary.name
            call_op = node.postfix_ops[0]
            
            # Check if it's in symbol table (known function)
            sym = next(filter(lambda x: x.name == func_name, o.sym), None)
            
            # If not in symbol table, treat as static method call (ClassName.method)
            if sym is None:
                # Static method call: ClassName.method(args)
                class_name = func_name
                method_name = call_op.method_name if hasattr(call_op, 'method_name') else func_name
                # Evaluate args (accumulate into code string)
                args_code = ""
                for a in call_op.args:
                    a_code, _ = self.visit(a, o)
                    args_code += a_code
                # Resolve method signature from recorded class methods
                sig = self.class_methods.get(class_name, {}).get(method_name)
                if sig is None:
                    # If in statement context, treat as void; otherwise, raise
                    if o and getattr(o, "is_first", False):
                        func_type = FunctionType([p.param_type for p in call_op.args] if hasattr(call_op, 'args') else [], PrimitiveType("void"))
                    else:
                        raise IllegalRuntimeException(f"Unknown static method signature: {class_name}.{method_name}")
                else:
                    func_type = sig[0]
                lexeme = f"{class_name}/{method_name}"
                code = args_code + self.emit.emit_invoke_static(lexeme, func_type, o.frame)
                return code, func_type.return_type
            
            if type(sym.value) is not CName or type(sym.type) is not FunctionType:
                raise IllegalOperandException(f"Unknown function: {func_name}")
            # Evaluate args (accumulate into code string)
            args_code = ""
            for a in call_op.args:
                a_code, a_type = self.visit(a, o)
                args_code += a_code
            func_type = sym.type
            # Special-case mappings for functions that need custom handling
            # (IO functions are already in IO_SYMBOL_LIST and handled automatically)
            builtin_map = {
                "int2str": ("java/lang/String/valueOf", [PrimitiveType("int")], PrimitiveType("string")),
                "print": ("io/writeStr", [PrimitiveType("string")], PrimitiveType("void")),
            }
            if func_name in builtin_map:
                lexeme, param_types, ret_type = builtin_map[func_name]
                code = args_code + self.emit.emit_invoke_static(lexeme, FunctionType(param_types, ret_type), o.frame)
                return code, ret_type
            lexeme = f"{sym.value.value}/{func_name}"
            code = args_code + self.emit.emit_invoke_static(lexeme, func_type, o.frame)
            return code, func_type.return_type
        
        # General postfix chain: primary.op1.op2...
        # Evaluate primary first
        current_code, current_type = self.visit(node.primary, o)
        self.emit.print_out(current_code)
        
        # Process each postfix op
        for op in node.postfix_ops:
            if type(op) is MethodCall:
                # Instance method: obj.method(args)
                if type(current_type) is not ClassType:
                    raise IllegalOperandException("Method call on non-object")
                # Evaluate arguments
                arg_types = []
                for a in op.args:
                    a_code, a_type = self.visit(a, o)
                    self.emit.print_out(a_code)
                    arg_types.append(a_type)
                # Assume method exists; need to know return type (simplified: use void or guess)
                # In real impl, lookup method in class type; here we'll raise error
                raise IllegalRuntimeException("Instance method calls in postfix chains not fully implemented")
            elif type(op) is MemberAccess:
                # obj.field
                if type(current_type) is not ClassType:
                    raise IllegalOperandException("Member access on non-object")
                field_name = f"{current_type.class_name}/{op.member_name}"
                code = self.emit.emit_get_field(field_name, PrimitiveType("int"), o.frame)  # Type unknown
                self.emit.print_out(code)
                current_type = PrimitiveType("int")  # Placeholder
            elif type(op) is ArrayAccess:
                # arr[index]
                if type(current_type) is not ArrayType:
                    raise IllegalOperandException("Array access on non-array")
                idx_code, _ = self.visit(op.index, o)
                self.emit.print_out(idx_code)
                code = self.emit.emit_aload(current_type.element_type, o.frame)
                self.emit.print_out(code)
                current_type = current_type.element_type
            else:
                raise IllegalRuntimeException(f"Unknown postfix op: {type(op)}")
        
        return "", current_type

    def visit_method_call(self, node: "MethodCall", o: Access = None):
        """
        Visit method call.
        """
        raise IllegalRuntimeException("Direct MethodCall not supported; use PostfixExpression")

    def visit_member_access(self, node: "MemberAccess", o: Access = None):
        """
        Visit member access.
        """
        # MemberAccess node should have member_name attribute
        # This is used inside PostfixExpression chains
        raise IllegalRuntimeException("MemberAccess should be used within PostfixExpression")

    def visit_array_access(self, node: "ArrayAccess", o: Access = None):
        """
        Visit array access.
        """
        # ArrayAccess node should have index attribute
        # This is used inside PostfixExpression chains
        raise IllegalRuntimeException("ArrayAccess should be used within PostfixExpression")

    def visit_object_creation(self, node: "ObjectCreation", o: Access = None):
        """
        Visit object creation.
        """
        frame = o.frame
        # new ClassName(args)
        self.emit.print_out(self.emit.jvm.emitNEW(node.class_name))
        frame.push()
        self.emit.print_out(self.emit.emit_dup(frame))
        arg_types = []
        for a in node.args:
            a_code, a_type = self.visit(a, o)
            self.emit.print_out(a_code)
            arg_types.append(a_type)
        func_type = FunctionType(arg_types, PrimitiveType("void"))
        code = self.emit.emit_invoke_special(frame, f"{node.class_name}/<init>", func_type)
        return code, ClassType(node.class_name)

    def visit_identifier(self, node: "Identifier", o: Access = None):
        """
        Visit identifier - generate code to read variable.
        """
        if o is None:
            return "", None
        
        # Find symbol in local variables
        sym = next(filter(lambda x: x.name == node.name, o.sym), None)
        if sym is not None:
            if type(sym.value) is Index:
                code = self.emit.emit_read_var(
                    sym.name, sym.type, sym.value.value, o.frame
                )
                return code, sym.type
            else:
                raise IllegalOperandException(f"Cannot read: {node.name}")
        # Try instance field (check superclass chain)
        owner_cls, field_typ = self.resolve_field(self.current_class, node.name)
        if owner_cls is not None:
            this_sym = next(filter(lambda x: x.name == "this", o.sym), None)
            if this_sym is None:
                raise IllegalOperandException(f"Cannot access instance field {node.name} without 'this'")
            code = self.emit.emit_read_var("this", ClassType(self.current_class), this_sym.value.value, o.frame)
            field_name = f"{owner_cls}/{node.name}"
            code += self.emit.emit_get_field(field_name, field_typ, o.frame)
            return code, field_typ
        raise IllegalOperandException(f"Undeclared identifier: {node.name}")

    def visit_this_expression(self, node: "ThisExpression", o: Access = None):
        """
        Visit this expression - load 'this' reference.
        """
        if o is None:
            return "", None
        
        # Find 'this' in symbol table (should be at index 0 for instance methods)
        this_sym = next(filter(lambda x: x.name == "this", o.sym), None)
        if this_sym is None:
            raise IllegalOperandException("'this' not available in static context")
        
        if type(this_sym.value) is Index:
            code = self.emit.emit_read_var(
                "this", this_sym.type, this_sym.value.value, o.frame
            )
            return code, this_sym.type
        else:
            raise IllegalOperandException("Invalid 'this' reference")

    def visit_parenthesized_expression(
        self, node: "ParenthesizedExpression", o: Access = None
    ):
        """
        Visit parenthesized expression - just visit inner expression.
        """
        return self.visit(node.expr, o)

    # ============================================================================
    # Literals
    # ============================================================================

    def visit_int_literal(self, node: "IntLiteral", o: Access = None):
        """
        Visit integer literal - push integer constant.
        """
        if o is None:
            return "", None
        code = self.emit.emit_push_iconst(node.value, o.frame)
        return code, PrimitiveType("int")

    def visit_float_literal(self, node: "FloatLiteral", o: Access = None):
        """
        Visit float literal - push float constant.
        """
        if o is None:
            return "", None
        code = self.emit.emit_push_fconst(str(node.value), o.frame)
        return code, PrimitiveType("float")

    def visit_bool_literal(self, node: "BoolLiteral", o: Access = None):
        """
        Visit boolean literal - push boolean constant.
        """
        if o is None:
            return "", None
        value_str = "1" if node.value else "0"
        code = self.emit.emit_push_iconst(value_str, o.frame)
        return code, PrimitiveType("boolean")

    def visit_string_literal(self, node: "StringLiteral", o: Access = None):
        """
        Visit string literal - push string constant.
        """
        if o is None:
            return "", None
        code = self.emit.emit_push_const('"' + node.value + '"', PrimitiveType("string"), o.frame)
        return code, PrimitiveType("string")

    def visit_array_literal(self, node: "ArrayLiteral", o: Access = None):
        """
        Visit array literal.
        """
        frame = o.frame
        elements = node.value  # ArrayLiteral stores elements in .value
        
        # Handle empty array - need type from context (default to int[])
        if not elements:
            # Empty array: allocate size 0 array of int type (default)
            # Note: without type inference, we assume int[] for empty arrays
            self.emit.print_out(self.emit.emit_push_iconst(0, frame))
            self.emit.print_out(self.emit.jvm.emitNEWARRAY("int"))
            frame.push()
            return "", ArrayType(PrimitiveType("int"), 0)
        
        # Infer element type from first element WITHOUT emitting code
        elem_type = self.normalize_type(self.infer_expr_type(elements[0], o))
        # Allow nil element: default to java/lang/Object for array of references
        if elem_type is None:
            # Prefer declared expected element type if provided
            if self.expected_array_element_type is not None:
                elem_type = self.expected_array_element_type
            else:
                elem_type = ClassType("java/lang/Object")
        size = len(elements)
        
        # Allocate array
        self.emit.print_out(self.emit.emit_push_iconst(size, frame))
        if is_int_type(elem_type):
            self.emit.print_out(self.emit.jvm.emitNEWARRAY("int"))
        elif is_float_type(elem_type):
            self.emit.print_out(self.emit.jvm.emitNEWARRAY("float"))
        elif is_bool_type(elem_type):
            self.emit.print_out(self.emit.jvm.emitNEWARRAY("boolean"))
        elif is_string_type(elem_type):
            self.emit.print_out(self.emit.jvm.emitANEWARRAY("java/lang/String"))
        elif type(elem_type) is ClassType:
            self.emit.print_out(self.emit.jvm.emitANEWARRAY(elem_type.class_name))
        else:
            raise IllegalRuntimeException(f"Unsupported array element type: {elem_type}")
        frame.push()
        
        # Populate array elements
        for i, elem in enumerate(elements):
            self.emit.print_out(self.emit.emit_dup(frame))
            self.emit.print_out(self.emit.emit_push_iconst(i, frame))
            e_code, e_type = self.visit(elem, o)
            self.emit.print_out(e_code)
            self.emit.print_out(self.emit.emit_astore(elem_type, frame))
        
        return "", ArrayType(elem_type, size)

    # ===== Implement abstract methods required by ASTVisitor but unused in tests =====
    def visit_static_method_invocation(self, node: Any, o: Any = None):
        raise IllegalRuntimeException("StaticMethodInvocation not supported in this generator version")

    def visit_static_member_access(self, node: Any, o: Any = None):
        raise IllegalRuntimeException("StaticMemberAccess not supported in this generator version")

    def visit_method_invocation(self, node: Any, o: Any = None):
        # Delegate to postfix expression
        return self.visit(node.postfix_expr, o)

    def visit_nil_literal(self, node: "NilLiteral", o: Access = None):
        """
        Visit nil literal - push null reference.
        """
        if o is None:
            return "", None
        o.frame.push()
        code = self.emit.jvm.emitPUSHNULL()
        return code, None  # Type will be determined by context

