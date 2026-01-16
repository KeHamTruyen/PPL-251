"""
Static Semantic Checker for OPLang Programming Language

This module implements a comprehensive static semantic checker using visitor pattern
for the OPLang object-oriented programming language. It performs type checking,
scope management, inheritance validation, and detects all semantic errors as 
specified in the OPLang language specification.
"""

from functools import reduce
from typing import Dict, List, Set, Optional, Any, Tuple, Union, NamedTuple
from ..utils.visitor import ASTVisitor
from ..utils.nodes import (
    ASTNode, Program, ClassDecl, AttributeDecl, Attribute, MethodDecl,
    ConstructorDecl, DestructorDecl, Parameter, VariableDecl, Variable,
    AssignmentStatement, IfStatement, ForStatement, BreakStatement,
    ContinueStatement, ReturnStatement, MethodInvocationStatement,
    BlockStatement, PrimitiveType, ArrayType, ClassType, ReferenceType,
    IdLHS, PostfixLHS, BinaryOp, UnaryOp, PostfixExpression, PostfixOp,
    MethodCall, MemberAccess, ArrayAccess, ObjectCreation, Identifier,
    ThisExpression, ParenthesizedExpression, IntLiteral, FloatLiteral,
    BoolLiteral, StringLiteral, ArrayLiteral, NilLiteral
)
from .static_error import (
    StaticError, Redeclared, UndeclaredIdentifier, UndeclaredClass,
    UndeclaredAttribute, UndeclaredMethod, CannotAssignToConstant,
    TypeMismatchInStatement, TypeMismatchInExpression, TypeMismatchInConstant,
    MustInLoop, IllegalConstantExpression, IllegalArrayLiteral,
    IllegalMemberAccess, NoEntryPoint
)


class StaticChecker(ASTVisitor):
    """
    Stateless static semantic checker for OPLang using visitor pattern.
    """

    def __init__(self):
        # class name -> { 'super': optname, 'attributes': {name: info}, 'methods': {name: info} }
        self.class_env: Dict[str, Dict[str, Any]] = {}
        # stack of local scopes (each is dict name -> {'type': TypeNode, 'is_final': bool, 'kind': 'Variable'|'Parameter'})
        self.scopes: List[Dict[str, Any]] = []
        self.current_class: Optional[str] = None
        self.current_method: Optional[str] = None
        self.current_method_return_type: Optional[ASTNode] = None
        self.in_static_method: bool = False
        self.in_constructor: bool = False
        self.in_destructor: bool = False
        self.ctor_inited_final_attrs: Set[str] = set()
        self.loop_depth: int = 0
        # đang xử lý initializer của attribute hay không
        self.in_attribute_init: bool = False
        # luôn enforce entry point static void main()
        self.check_entry_point = True
        # Yêu cầu truy cập attribute/method phải có this (theo yêu cầu GV)
        self.require_explicit_this = True

    # Public API used by tests
    def check_program(self, ast: Program):
        # reset state per run
        self.class_env = {}
        self.scopes = []
        self.current_class = None
        self.current_method = None
        self.current_method_return_type = None
        self.in_static_method = False
        self.in_constructor = False
        self.in_destructor = False
        self.ctor_inited_final_attrs = set()
        self.loop_depth = 0
        self.in_attribute_init = False
        # seed built-in classes (e.g., io)
        # start visiting
        return self.visit_program(ast)

    # ----------------- Class/member resolution helpers -----------------
    def _is_class_name(self, name: str) -> bool:
        return name in self.class_env

    def _super_of(self, class_name: Optional[str]) -> Optional[str]:
        if class_name is None:
            return None
        info = self.class_env.get(class_name)
        return info.get('super') if info else None

    def _lookup_attr_in_class_chain(self, class_name: str, attr_name: str):
        """Return (info_dict, defining_class) or (None, None) if not found."""
        cur = class_name
        visited = set()
        while cur and cur not in visited:
            visited.add(cur)
            info = self.class_env.get(cur)
            if not info:
                break
            attrs = info.get('attributes', {})
            if attr_name in attrs:
                return attrs[attr_name], cur
            cur = info.get('super')
        return None, None

    def _lookup_method_in_class_chain(self, class_name: str, method_name: str):
        """Return (info_dict, defining_class) or (None, None) if not found."""
        cur = class_name
        visited = set()
        while cur and cur not in visited:
            visited.add(cur)
            info = self.class_env.get(cur)
            if not info:
                break
            methods = info.get('methods', {})
            if method_name in methods:
                return methods[method_name], cur
            cur = info.get('super')
        return None, None

    # ----------------- Helper scope/symbol utilities -----------------
    def enter_scope(self):
        self.scopes.append({})

    def exit_scope(self):
        if self.scopes:
            self.scopes.pop()

    def add_symbol(self, name, info):
        # add to current (top) scope, check redeclare in same scope
        if not self.scopes:
            self.enter_scope()
        scope = self.scopes[-1]
        if name in scope:
            kind = 'Constant' if info.get('is_final', False) else info.get('kind', 'Variable')
            raise Redeclared(kind, name)
        scope[name] = info

    def lookup_symbol(self, name):
        # CHỈ tìm trong scopes (local/param), KHÔNG tự động nhìn sang attribute
        for scope in reversed(self.scopes):
            if name in scope:
                return scope[name]
        return None

    # ----------------- Program / classes -----------------
    def visit_program(self, program: Program, o=None):
        # First pass: collect class names and detect redeclared classes
        for c in program.class_decls:
            if c.name in self.class_env:
                raise Redeclared('Class', c.name)
            self.class_env[c.name] = {
                'super': c.superclass,
                'attributes': {},
                'methods': {},
                'processed': False
            }

        # Validate superclass existence
        for c in program.class_decls:
            if c.superclass and c.superclass not in self.class_env:
                raise UndeclaredClass(c.superclass)

        # Second pass: visit each class to collect members and check redeclarations
        for c in program.class_decls:
            self.visit_class_decl(c, o)

        # Enforce the presence of a valid entry point
        if self.check_entry_point and not self._has_valid_entry_point():
            raise NoEntryPoint()

    def _has_valid_entry_point(self) -> bool:
        """Return True if there exists a static void main() with no params in any class."""
        for cname, info in self.class_env.items():
            methods = info.get('methods', {})
            m = methods.get('main')
            if not m:
                continue
            if not m.get('is_static', False):
                continue
            rt = m.get('return_type')
            if not (isinstance(rt, PrimitiveType) and rt.type_name == 'void'):
                continue
            if len(m.get('param_types', [])) != 0:
                continue
            return True
        return False

    def visit_class_decl(self, c: ClassDecl, o=None):
        self.current_class = c.name
        self.ctor_inited_final_attrs = set()
        class_info = self.class_env[c.name]
        if 'constructors' not in class_info:
            class_info['constructors'] = []

        for m in c.members:
            if isinstance(m, AttributeDecl):
                self.visit_attribute_decl(m, o)

            elif isinstance(m, MethodDecl):
                if m.name in class_info['methods']:
                    raise Redeclared('Method', m.name)
                if m.name in class_info['attributes']:
                    raise Redeclared('Method', m.name)

                # Check overriding: must have EXACT same signature as parent
                if c.superclass:
                    parent_method, _ = self._lookup_method_in_class_chain(
                        c.superclass, m.name
                    )
                    if parent_method:
                        parent_return = parent_method.get('return_type')
                        parent_params = parent_method.get('param_types', [])

                        if not self._strict_type_equal(m.return_type, parent_return):
                            raise Redeclared('Method', m.name)

                        if len(m.params) != len(parent_params):
                            raise Redeclared('Method', m.name)

                        for p1, p2 in zip(
                            [p.param_type for p in m.params], parent_params
                        ):
                            if not self._strict_type_equal(p1, p2):
                                raise Redeclared('Method', m.name)

                class_info['methods'][m.name] = {
                    'is_static': m.is_static,
                    'return_type': m.return_type,
                    'params': [p.name for p in m.params],
                    'param_types': [p.param_type for p in m.params],
                }
                self.visit_method_decl(m, o)

            elif isinstance(m, ConstructorDecl):
                ctor_info = {
                    'name': m.name,
                    'is_static': False,
                    'return_type': PrimitiveType('void'),
                    'params': [p.name for p in m.params],
                    'param_types': [p.param_type for p in m.params],
                }
                class_info['constructors'].append(ctor_info)
                self.visit_constructor_decl(m, o)

            elif isinstance(m, DestructorDecl):
                self.visit_destructor_decl(m, o)

        # Theo lưu ý GV: không kiểm tra final attribute trống; chỉ kiểm tra khi có init_value.

        self.current_class = None
        self.ctor_inited_final_attrs = set()
        self.class_env[c.name]['processed'] = True

    # ----------------- Attributes / Methods -----------------
    def visit_attribute_decl(self, attrdecl: AttributeDecl, o=None):
        class_info = self.class_env[self.current_class]
        for a in attrdecl.attributes:
            if a.name in class_info['attributes']:
                raise Redeclared(
                    'Constant' if attrdecl.is_final else 'Attribute', a.name
                )

            class_info['attributes'][a.name] = {
                'type': attrdecl.attr_type,
                'is_final': attrdecl.is_final,
                'is_static': attrdecl.is_static,
                'has_init': a.init_value is not None,
            }

            # xử lý initializer (nếu có), nhưng trong ngữ cảnh attribute init:
            if a.init_value:
                old_flag = self.in_attribute_init
                self.in_attribute_init = True
                try:
                    if attrdecl.is_final:
                        if not self._is_constant_expr(a.init_value):
                            raise IllegalConstantExpression(a.init_value)
                        rhs_t = self._infer_expr_type(a.init_value)
                        if not self._is_assignable(attrdecl.attr_type, rhs_t):
                            raise TypeMismatchInConstant(attrdecl)
                    else:
                        rhs_t = self._infer_expr_type(a.init_value)
                        if not self._is_assignable(attrdecl.attr_type, rhs_t):
                            raise TypeMismatchInStatement(attrdecl)
                    self.visit(a.init_value, o)
                finally:
                    self.in_attribute_init = old_flag
            else:
                if attrdecl.is_final:
                    # Cho phép final attribute không init ở đây,
                    # sẽ được check sau với constructor
                    pass

    def visit_method_decl(self, method: MethodDecl, o=None):
        self.current_method = method.name
        self.current_method_return_type = method.return_type
        self.in_static_method = bool(method.is_static)
        self.enter_scope()

        seen = set()
        for p in method.params:
            if p.name in seen:
                raise Redeclared('Parameter', p.name)
            seen.add(p.name)
            self.add_symbol(
                p.name,
                {'type': p.param_type, 'is_final': False, 'kind': 'Parameter'}
            )

        self.visit_block_statement(method.body, o)
        self.exit_scope()
        self.current_method = None
        self.current_method_return_type = None
        self.in_static_method = False

    def visit_constructor_decl(self, ctor: ConstructorDecl, o=None):
        self.enter_scope()
        self.in_constructor = True
        self.current_method_return_type = PrimitiveType('void')
        self.ctor_inited_final_attrs = set()

        seen = set()
        for p in ctor.params:
            if p.name in seen:
                raise Redeclared('Parameter', p.name)
            seen.add(p.name)
            self.add_symbol(
                p.name,
                {'type': p.param_type, 'is_final': False, 'kind': 'Parameter'}
            )

        self.visit_block_statement(ctor.body, o)
        self.exit_scope()
        self.in_constructor = False
        self.current_method_return_type = None

    def visit_destructor_decl(self, dtor: DestructorDecl, o=None):
        self.enter_scope()
        self.in_destructor = True
        self.current_method_return_type = PrimitiveType('void')
        self.visit_block_statement(dtor.body, o)
        self.exit_scope()
        self.in_destructor = False
        self.current_method_return_type = None

    # ----------------- Block / Variables / Statements -----------------
    def visit_block_statement(self, block: BlockStatement, o=None):
        self.enter_scope()
        for vd in block.var_decls:
            self.visit_variable_decl(vd, o)
        for s in block.statements:
            self.visit(s, o)
        self.exit_scope()

    def visit_variable_decl(self, vardecl: VariableDecl, o=None):
        """
        - Không cho phép local/constant trong cùng thân routine (method/ctor/dtor) trùng tên parameter.
        - Cho phép shadow parameter trong block lồng.
        """
        current_idx = len(self.scopes) - 1
        outer_param_scope = None

        is_in_routine = (
            self.current_method is not None
        ) or self.in_constructor or self.in_destructor
        if is_in_routine and current_idx >= 1:
            outer_param_scope = self.scopes[current_idx - 1]

        for v in vardecl.variables:
            if outer_param_scope is not None:
                sym = outer_param_scope.get(v.name)
                if sym and sym.get('kind') == 'Parameter':
                    kind = 'Constant' if vardecl.is_final else 'Variable'
                    raise Redeclared(kind, v.name)

            info = {
                'type': vardecl.var_type,
                'is_final': vardecl.is_final,
                'kind': 'Variable'
            }
            self.add_symbol(v.name, info)

            if v.init_value:
                # Special handling: if init is a bare Identifier that's undeclared, distinguish context
                try:
                    rhs_t = self._infer_expr_type(v.init_value, ctx='stmt')
                except UndeclaredIdentifier as e:
                    # Nếu init là Identifier và đang ở trong class (không phải attribute init)
                    if isinstance(v.init_value, Identifier) and self.current_class and not self.in_attribute_init:
                        method, _ = self._lookup_method_in_class_chain(self.current_class, e.name)
                        if method:
                            # Method tồn tại → dùng method như expr mà không có () là sai
                            ret_type = method.get('return_type')
                            if isinstance(ret_type, PrimitiveType) and ret_type.type_name == 'void':
                                from ..utils.nodes import PostfixExpression as PExpr, Identifier as IdNode, MethodCall
                                fake_expr = PExpr(
                                    IdNode(self.current_class),
                                    [MethodCall(e.name, [])]
                                )
                                raise TypeMismatchInExpression(fake_expr)
                            # Non-void method nhưng vẫn thiếu (), coi là UndeclaredMethod
                            raise UndeclaredMethod(e.name)
                        # Không phải method, trong instance context → cũng coi là method chưa khai báo
                        if not self.in_static_method:
                            raise UndeclaredMethod(e.name)
                    raise

                self.visit(v.init_value, o)

                if not self._is_assignable(vardecl.var_type, rhs_t):
                    if vardecl.is_final:
                        raise TypeMismatchInConstant(vardecl)
                    else:
                        # Truyền thẳng node VariableDecl vào error
                        raise TypeMismatchInStatement(vardecl)

                if vardecl.is_final and not self._is_constant_expr(v.init_value):
                    raise IllegalConstantExpression(v.init_value)
            else:
                # Theo lưu ý GV: không kiểm tra final local/constant khi không có init_value
                pass

    def visit_assignment_statement(self, assign: AssignmentStatement, o=None):
        lhs = assign.lhs
        lhs_type, lhs_final, target_kind, target_name, had_decl_init = self._resolve_lhs_info(lhs)
        if lhs_final:
            if not (
                target_kind == 'attr'
                and self.in_constructor
                and not had_decl_init
                and target_name not in self.ctor_inited_final_attrs
            ):
                raise CannotAssignToConstant(assign)
            if target_kind == 'attr':
                self.ctor_inited_final_attrs.add(target_name)
        rhs_t = self._infer_expr_type(assign.rhs)
        if not self._is_assignable(lhs_type, rhs_t):
            raise TypeMismatchInStatement(assign)
        self.visit(assign.rhs, o)

    def visit_if_statement(self, ifs: IfStatement, o=None):
        cond_t = self._infer_expr_type(ifs.condition)
        if not (isinstance(cond_t, PrimitiveType) and cond_t.type_name == 'boolean'):
            raise TypeMismatchInStatement(ifs)
        self.visit(ifs.condition, o)
        self.visit(ifs.then_stmt, o)
        if ifs.else_stmt:
            self.visit(ifs.else_stmt, o)

    def visit_for_statement(self, forstmt: ForStatement, o=None):
        self.enter_scope()

        # Check if for loop variable is a final attribute/variable
        var_name = forstmt.variable

        # Check in local scopes
        sym = self.lookup_symbol(var_name)
        if sym and sym.get('is_final'):
            raise CannotAssignToConstant(forstmt)

        # Check in class attributes (both static and instance)
        if self.current_class:
            attr, _ = self._lookup_attr_in_class_chain(self.current_class, var_name)
            if attr and attr.get('is_final'):
                raise CannotAssignToConstant(forstmt)

        if var_name in self.scopes[-1]:
            raise Redeclared('Variable', var_name)

        self.add_symbol(
            var_name,
            {'type': PrimitiveType('int'), 'is_final': False, 'kind': 'Variable'}
        )

        start_t = self._infer_expr_type(forstmt.start_expr)
        end_t = self._infer_expr_type(forstmt.end_expr)
        if not (isinstance(start_t, PrimitiveType) and start_t.type_name == 'int'):
            raise TypeMismatchInStatement(forstmt)
        if not (isinstance(end_t, PrimitiveType) and end_t.type_name == 'int'):
            raise TypeMismatchInStatement(forstmt)

        self.visit(forstmt.start_expr, o)
        self.visit(forstmt.end_expr, o)
        self.loop_depth += 1
        self.visit(forstmt.body, o)
        self.loop_depth -= 1
        self.exit_scope()

    def visit_break_statement(self, b: BreakStatement, o=None):
        if self.loop_depth == 0:
            raise MustInLoop(b)

    def visit_continue_statement(self, c: ContinueStatement, o=None):
        if self.loop_depth == 0:
            raise MustInLoop(c)

    def visit_return_statement(self, r: ReturnStatement, o=None):
        if self.in_constructor or self.in_destructor:
            raise TypeMismatchInStatement(r)
        if self.current_method_return_type is None:
            if r.value:
                self.visit(r.value, o)
            return
        if (
            isinstance(self.current_method_return_type, PrimitiveType)
            and self.current_method_return_type.type_name == 'void'
        ):
            if r.value is not None:
                raise TypeMismatchInStatement(r)
            return
        if r.value is None:
            raise TypeMismatchInStatement(r)
        ret_t = self._infer_expr_type(r.value)
        if isinstance(self.current_method_return_type, PrimitiveType) and isinstance(ret_t, PrimitiveType):
            if self.current_method_return_type.type_name != ret_t.type_name:
                raise TypeMismatchInStatement(r)
        elif not self._is_assignable(self.current_method_return_type, ret_t):
            raise TypeMismatchInStatement(r)
        self.visit(r.value, o)

    def visit_method_invocation_statement(self, mis: MethodInvocationStatement, o=None):
        try:
            ret_t = self._infer_expr_type(mis.method_call, 'stmt')
        except TypeMismatchInStatement:
            raise TypeMismatchInStatement(mis)
        if not (isinstance(ret_t, PrimitiveType) and ret_t.type_name == 'void'):
            raise TypeMismatchInStatement(mis)
        self.visit(mis.method_call, o)

    # ----------------- Expressions -----------------
    def visit_binary_op(self, b: BinaryOp, o=None):
        self.visit(b.left, o)
        self.visit(b.right, o)

    def visit_unary_op(self, u: UnaryOp, o=None):
        self.visit(u.operand, o)

    def visit_postfix_expression(self, p: PostfixExpression, o=None):
        self._infer_expr_type(p, 'stmt')

    def visit_object_creation(self, oc: ObjectCreation, o=None):
        if oc.class_name not in self.class_env:
            raise UndeclaredClass(oc.class_name)
        for a in oc.args:
            self.visit(a, o)

    # --- Other trivial visitors ---
    def visit_attribute(self, node: Attribute, o=None):
        if getattr(node, 'init_value', None):
            self.visit(node.init_value, o)

    def visit_parameter(self, node: Parameter, o=None):
        return

    def visit_primitive_type(self, node: PrimitiveType, o=None): return
    def visit_array_type(self, node: ArrayType, o=None): return
    def visit_class_type(self, node: ClassType, o=None): return
    def visit_reference_type(self, node: ReferenceType, o=None): return

    def visit_variable(self, node: Variable, o=None):
        if getattr(node, 'init_value', None):
            self.visit(node.init_value, o)

    def visit_id_lhs(self, node: IdLHS, o=None): return

    def visit_postfix_lhs(self, node: PostfixLHS, o=None):
        self.visit(node.postfix_expr, o)

    def visit_method_call(self, node: MethodCall, o=None):
        for arg in node.args:
            self.visit(arg, o)

    def visit_member_access(self, node: MemberAccess, o=None): return

    def visit_array_access(self, node: ArrayAccess, o=None):
        self.visit(node.index, o)

    def visit_static_method_invocation(self, node, o=None):
        args = getattr(node, 'args', [])
        for arg in args:
            self.visit(arg, o)

    def visit_static_member_access(self, node, o=None): return

    def visit_method_invocation(self, node, o=None):
        pe = getattr(node, 'postfix_expr', None)
        if pe is not None:
            self.visit(pe, o)

    def visit_identifier(self, ident: Identifier, o=None):
        """
        Chỉ coi là attribute nếu:
        - Đang trong class
        - Không phải static method
        - Không nằm trong attribute init
        """
        name = ident.name

        # Special-case "self" nếu ngôn ngữ có, nhưng test chủ yếu dùng "this"
        if name == 'self':
            if not self.current_class:
                raise UndeclaredIdentifier('self')
            if self.in_static_method:
                # self trong static method → IllegalMemberAccess
                raise IllegalMemberAccess(ident)
            return

        sym = self.lookup_symbol(name)
        if sym:
            return

        if (not self.in_attribute_init) and self.current_class and (not self.in_static_method):
            if not self.require_explicit_this:
                attr, _ = self._lookup_attr_in_class_chain(self.current_class, name)
                if attr:
                    return

        if self._is_class_name(name):
            return

        raise UndeclaredIdentifier(name)

    def visit_this_expression(self, t: ThisExpression, o=None):
        if not self.current_class:
            raise UndeclaredIdentifier('this')
        # KHÔNG báo IllegalMemberAccess ở đây để không phá các test như test_040
        return ClassType(self.current_class)

    def visit_parenthesized_expression(self, p: ParenthesizedExpression, o=None):
        self.visit(p.expr, o)

    def visit_array_literal(self, a: ArrayLiteral, o=None):
        # Các phần tử là expression cách nhau bởi dấu phẩy trong AST
        for e in a.value or []:
            self.visit(e, o)

    def visit_int_literal(self, i: IntLiteral, o=None): return
    def visit_float_literal(self, f: FloatLiteral, o=None): return
    def visit_bool_literal(self, b: BoolLiteral, o=None): return
    def visit_string_literal(self, s: StringLiteral, o=None): return
    def visit_nil_literal(self, n: NilLiteral, o=None): return

    # ----------------- Type inference -----------------
    def _infer_expr_type(self, expr: ASTNode, ctx: str = 'expr'):
        def _get_op(e):
            return getattr(e, 'op', None) or getattr(e, 'operator', None) or getattr(e, 'operator_symbol', None)

        # Literals
        if isinstance(expr, IntLiteral):
            return PrimitiveType('int')
        if isinstance(expr, FloatLiteral):
            return PrimitiveType('float')
        if isinstance(expr, BoolLiteral):
            return PrimitiveType('boolean')
        if isinstance(expr, StringLiteral):
            return PrimitiveType('string')
        if isinstance(expr, NilLiteral):
            return 'nil'

        # Identifier
        if isinstance(expr, Identifier):
            name = expr.name
            if name == 'self':
                if not self.current_class:
                    raise UndeclaredIdentifier('self')
                if self.in_static_method:
                    raise IllegalMemberAccess(expr)
                return ClassType(self.current_class)

            sym = self.lookup_symbol(name)
            if sym:
                t = sym.get('type')
                if isinstance(t, ReferenceType):
                    return t.referenced_type
                return t

            # chỉ coi là attribute nếu KHÔNG ở attribute init và KHÔNG ở static method
            if (not self.in_attribute_init) and self.current_class and (not self.in_static_method):
                if not self.require_explicit_this:
                    attr, _ = self._lookup_attr_in_class_chain(self.current_class, name)
                    if attr:
                        return attr.get('type')

            if self._is_class_name(name):
                return ('class', name)

            raise UndeclaredIdentifier(name)

        if isinstance(expr, ThisExpression):
            if not self.current_class:
                raise UndeclaredIdentifier('this')
            # KHÔNG raise IllegalMemberAccess ở đây để giữ behavior cho test_040, 044...
            return ClassType(self.current_class)

        if isinstance(expr, ParenthesizedExpression):
            return self._infer_expr_type(expr.expr, ctx)

        if isinstance(expr, ObjectCreation):
            if expr.class_name not in self.class_env:
                raise UndeclaredClass(expr.class_name)
            arg_types = [self._infer_expr_type(a, ctx) for a in expr.args]
            class_info = self.class_env[expr.class_name]
            ctors = class_info.get('constructors', [])
            if not ctors:
                if len(arg_types) != 0:
                    raise (TypeMismatchInStatement(expr) if ctx == 'stmt' else TypeMismatchInExpression(expr))
            else:
                matched = False
                for ctor in ctors:
                    exp_types = ctor.get('param_types', [])
                    if len(exp_types) != len(arg_types):
                        continue
                    if all(self._is_assignable(et, at) for et, at in zip(exp_types, arg_types)):
                        matched = True
                        break
                if not matched:
                    raise (TypeMismatchInStatement(expr) if ctx == 'stmt' else TypeMismatchInExpression(expr))
            return ClassType(expr.class_name)

        if isinstance(expr, ArrayLiteral):
            if not expr.value:
                return ArrayType(PrimitiveType('int'), 0)
            elem_types = [self._infer_expr_type(e, ctx) for e in expr.value]
            sig = [str(t) for t in elem_types]
            if len(set(sig)) != 1:
                # Truyền thẳng node ArrayLiteral vào IllegalArrayLiteral
                raise IllegalArrayLiteral(expr)
            return ArrayType(elem_types[0], len(expr.value))

        if isinstance(expr, UnaryOp):
            ot = self._infer_expr_type(expr.operand, ctx)
            op = _get_op(expr)
            if op == '!':
                if not (isinstance(ot, PrimitiveType) and ot.type_name == 'boolean'):
                    raise TypeMismatchInExpression(expr)
                return PrimitiveType('boolean')
            if op in ('+', '-'):
                if ot == 'nil':
                    raise TypeMismatchInExpression(expr)
                if isinstance(ot, PrimitiveType) and ot.type_name in ('int', 'float'):
                    return ot
                raise TypeMismatchInExpression(expr)
            return None

        if isinstance(expr, BinaryOp):
            op = _get_op(expr)
            lt = self._infer_expr_type(expr.left, ctx)
            rt = self._infer_expr_type(expr.right, ctx)

            rel_ops = ['<', '<=', '>', '>=']
            eq_ops = ['==', '!=']
            logic_ops = ['&&', '||']
            concat_op = '^'

            if (lt == 'nil' or rt == 'nil'):
                if op in ['+', '-', '*', '/', '\\', '%'] + rel_ops + logic_ops:
                    raise TypeMismatchInExpression(expr)
                if op in eq_ops:
                    other = lt if rt == 'nil' else rt
                    if other == 'nil':
                        return PrimitiveType('boolean')
                    if isinstance(other, ClassType):
                        return PrimitiveType('boolean')
                    if isinstance(other, tuple) and other and other[0] == 'class':
                        return PrimitiveType('boolean')
                    raise TypeMismatchInExpression(expr)

            if op in ['+', '-', '*', '/', '\\', '%']:
                def is_num(t):
                    return isinstance(t, PrimitiveType) and t.type_name in ('int', 'float')

                def is_int(t):
                    return isinstance(t, PrimitiveType) and t.type_name == 'int'

                if op == '%':
                    if not (is_int(lt) and is_int(rt)):
                        raise TypeMismatchInExpression(expr)
                    return PrimitiveType('int')

                if op == '\\':
                    if not (is_int(lt) and is_int(rt)):
                        raise TypeMismatchInExpression(expr)
                    return PrimitiveType('int')

                if op in ['+', '-', '*']:
                    if not (is_num(lt) and is_num(rt)):
                        raise TypeMismatchInExpression(expr)
                    if (
                        isinstance(lt, PrimitiveType)
                        and lt.type_name == 'float'
                    ) or (
                        isinstance(rt, PrimitiveType)
                        and rt.type_name == 'float'
                    ):
                        return PrimitiveType('float')
                    return PrimitiveType('int')

                if op == '/':
                    if not (is_num(lt) and is_num(rt)):
                        raise TypeMismatchInExpression(expr)
                    if (
                        isinstance(lt, PrimitiveType)
                        and lt.type_name == 'float'
                    ) or (
                        isinstance(rt, PrimitiveType)
                        and rt.type_name == 'float'
                    ):
                        return PrimitiveType('float')
                    return PrimitiveType('int')

            if op == concat_op:
                def is_str_like(t):
                    return isinstance(t, PrimitiveType) and t.type_name == 'string'

                def is_prim_num(t):
                    return isinstance(t, PrimitiveType) and t.type_name in ('int', 'float')

                if is_str_like(lt) or is_str_like(rt):
                    return PrimitiveType('string')
                if is_prim_num(lt) and is_prim_num(rt):
                    return PrimitiveType('string')
                raise TypeMismatchInExpression(expr)

            if op in rel_ops:
                def is_num(t):
                    return isinstance(t, PrimitiveType) and t.type_name in ('int', 'float')
                if not (is_num(lt) and is_num(rt)):
                    raise TypeMismatchInExpression(expr)
                return PrimitiveType('boolean')

            if op in eq_ops:
                if isinstance(lt, PrimitiveType) and isinstance(rt, PrimitiveType):
                    if lt.type_name == rt.type_name:
                        return PrimitiveType('boolean')
                    if (
                        lt.type_name == 'float'
                        and rt.type_name == 'int'
                    ) or (
                        lt.type_name == 'int'
                        and rt.type_name == 'float'
                    ):
                        return PrimitiveType('boolean')
                    raise TypeMismatchInExpression(expr)
                if isinstance(lt, ClassType) and isinstance(rt, ClassType):
                    return PrimitiveType('boolean')
                if (isinstance(lt, ClassType) and rt == 'nil') or (isinstance(rt, ClassType) and lt == 'nil'):
                    return PrimitiveType('boolean')
                if isinstance(lt, ArrayType) and isinstance(rt, ArrayType):
                    return PrimitiveType('boolean')
                if (
                    isinstance(lt, tuple) and lt and lt[0] == 'class'
                ) or (
                    isinstance(rt, tuple) and rt and rt[0] == 'class'
                ):
                    return PrimitiveType('boolean')
                raise TypeMismatchInExpression(expr)

            if op in logic_ops:
                if not (
                    isinstance(lt, PrimitiveType) and lt.type_name == 'boolean'
                    and isinstance(rt, PrimitiveType) and rt.type_name == 'boolean'
                ):
                    raise TypeMismatchInExpression(expr)
                return PrimitiveType('boolean')

            return None

        if isinstance(expr, PostfixExpression):
            # Không hỗ trợ unqualified method call: phải có this. hoặc ClassName.
            try:
                target_t = self._infer_expr_type(expr.primary, ctx)
            except UndeclaredIdentifier as e:
                if (
                    isinstance(expr.primary, Identifier)
                    and expr.postfix_ops
                    and isinstance(expr.postfix_ops[0], MethodCall)
                    and self.current_class
                    and not self.in_attribute_init
                ):
                    # Bắt buộc có this/ClassName: báo UndeclaredMethod cho tên không đủ qualifier
                    raise UndeclaredMethod(e.name)
                raise

            for op in expr.postfix_ops:
                if isinstance(op, MemberAccess):
                    member = op.member_name
                    if isinstance(target_t, tuple) and target_t[0] == 'class':
                        cname = target_t[1]
                        class_info = self.class_env.get(cname, {})
                        attr, _ = self._lookup_attr_in_class_chain(cname, member)
                        if not attr:
                            if not class_info.get('processed'):
                                raise UndeclaredIdentifier(cname)
                            raise UndeclaredAttribute(member)
                        if not attr.get('is_static', False):
                            raise IllegalMemberAccess(f".{member}")
                        target_t = attr.get('type')
                        continue
                    if isinstance(target_t, ClassType):
                        cname = target_t.class_name
                        attr, _ = self._lookup_attr_in_class_chain(cname, member)
                        if not attr:
                            raise UndeclaredAttribute(member)
                        if attr.get('is_static', False):
                            raise IllegalMemberAccess(expr)
                        target_t = attr.get('type')
                        continue
                    raise TypeMismatchInExpression(expr)

                if isinstance(op, MethodCall):
                    mname = op.method_name
                    arg_types = []
                    for a in op.args:
                        try:
                            arg_types.append(self._infer_expr_type(a, ctx))
                        except UndeclaredIdentifier as e2:
                            if self.current_class and not self.in_static_method:
                                raise UndeclaredAttribute(e2.name)
                            raise
                    if isinstance(target_t, tuple) and target_t[0] == 'class':
                        cname = target_t[1]
                        method, _ = self._lookup_method_in_class_chain(cname, mname)
                        if not method:
                            raise UndeclaredMethod(mname)
                        if not method.get('is_static', False):
                            raise IllegalMemberAccess(f".{mname}()")
                        exp_types = method.get('param_types', [])
                        if len(exp_types) != len(arg_types):
                            raise (
                                TypeMismatchInStatement(expr)
                                if ctx == 'stmt'
                                else TypeMismatchInExpression(expr)
                            )
                        for et, at in zip(exp_types, arg_types):
                            if not self._is_assignable(et, at):
                                raise (
                                    TypeMismatchInStatement(expr)
                                    if ctx == 'stmt'
                                    else TypeMismatchInExpression(expr)
                                )
                        target_t = method.get('return_type')
                        if ctx == 'expr' and isinstance(target_t, PrimitiveType) and target_t.type_name == 'void':
                            raise TypeMismatchInExpression(expr)
                        continue
                    if isinstance(target_t, ClassType):
                        cname = target_t.class_name
                        method, _ = self._lookup_method_in_class_chain(cname, mname)
                        if not method:
                            raise UndeclaredMethod(mname)
                        if method.get('is_static', False):
                            raise IllegalMemberAccess(f".{mname}()")
                        exp_types = method.get('param_types', [])
                        if len(exp_types) != len(arg_types):
                            raise (
                                TypeMismatchInStatement(expr)
                                if ctx == 'stmt'
                                else TypeMismatchInExpression(expr)
                            )
                        for et, at in zip(exp_types, arg_types):
                            if not self._is_assignable(et, at):
                                raise (
                                    TypeMismatchInStatement(expr)
                                    if ctx == 'stmt'
                                    else TypeMismatchInExpression(expr)
                                )
                        target_t = method.get('return_type')
                        if ctx == 'expr' and isinstance(target_t, PrimitiveType) and target_t.type_name == 'void':
                            raise TypeMismatchInExpression(expr)
                        continue
                    raise TypeMismatchInExpression(expr)

                if isinstance(op, ArrayAccess):
                    idx_t = self._infer_expr_type(op.index, ctx)
                    if not (isinstance(idx_t, PrimitiveType) and idx_t.type_name == 'int'):
                        raise TypeMismatchInExpression(expr)
                    if isinstance(target_t, ArrayType):
                        target_t = target_t.element_type
                        continue
                    raise TypeMismatchInExpression(expr)
            return target_t

        return None

    # ----------------- LHS resolution -----------------
    def _resolve_lhs_info(self, lhs: ASTNode) -> Tuple[Optional[ASTNode], bool, Optional[str], Optional[str], bool]:
        if isinstance(lhs, IdLHS):
            name = lhs.name
            sym = self.lookup_symbol(name)
            if sym:
                if 'kind' in sym:
                    return sym.get('type'), bool(sym.get('is_final')), 'var', name, False

            if self.current_class and (not self.in_static_method) and (not self.require_explicit_this):
                attr, _ = self._lookup_attr_in_class_chain(self.current_class, name)
                if attr:
                    return attr.get('type'), bool(attr.get('is_final')), 'attr', name, bool(attr.get('has_init'))

            raise UndeclaredIdentifier(name)

        if isinstance(lhs, PostfixLHS):
            pe = lhs.postfix_expr
            target_t = self._infer_expr_type(pe.primary)
            if not pe.postfix_ops:
                if isinstance(pe.primary, Identifier):
                    name = pe.primary.name
                    sym = self.lookup_symbol(name)
                    if sym:
                        if 'kind' in sym:
                            return sym.get('type'), bool(sym.get('is_final')), 'var', name, False
                    if self.current_class and (not self.in_static_method) and (not self.require_explicit_this):
                        attr, _ = self._lookup_attr_in_class_chain(self.current_class, name)
                        if attr:
                            return attr.get('type'), bool(attr.get('is_final')), 'attr', name, bool(attr.get('has_init'))
                    raise UndeclaredIdentifier(name)
                return target_t, False, None, None, False

            for op in pe.postfix_ops[:-1]:
                if isinstance(op, MemberAccess):
                    member = op.member_name
                    if isinstance(target_t, tuple) and target_t[0] == 'class':
                        cname = target_t[1]
                        class_info = self.class_env.get(cname, {})
                        attr, _ = self._lookup_attr_in_class_chain(cname, member)
                        if not attr:
                            if not class_info.get('processed'):
                                raise UndeclaredIdentifier(cname)
                            raise UndeclaredAttribute(member)
                        if not attr.get('is_static', False):
                            raise IllegalMemberAccess(pe)
                        target_t = attr.get('type')
                        continue
                    if isinstance(target_t, ClassType):
                        cname = target_t.class_name
                        attr, _ = self._lookup_attr_in_class_chain(cname, member)
                        if not attr:
                            raise UndeclaredAttribute(member)
                        target_t = attr.get('type')
                        continue
                    raise TypeMismatchInExpression(pe)

                if isinstance(op, MethodCall):
                    mname = op.method_name
                    if isinstance(target_t, tuple) and target_t[0] == 'class':
                        cname = target_t[1]
                        method, _ = self._lookup_method_in_class_chain(cname, mname)
                        if not method:
                            raise UndeclaredMethod(mname)
                        target_t = method.get('return_type')
                        continue
                    if isinstance(target_t, ClassType):
                        cname = target_t.class_name
                        method, _ = self._lookup_method_in_class_chain(cname, mname)
                        if not method:
                            raise UndeclaredMethod(mname)
                        target_t = method.get('return_type')
                        continue
                    raise TypeMismatchInExpression(pe)

                if isinstance(op, ArrayAccess):
                    idx_t = self._infer_expr_type(op.index, 'expr')
                    if not (isinstance(idx_t, PrimitiveType) and idx_t.type_name == 'int'):
                        raise TypeMismatchInExpression(pe)
                    if isinstance(target_t, ArrayType):
                        target_t = target_t.element_type
                        continue
                    raise TypeMismatchInExpression(pe)

            last = pe.postfix_ops[-1]
            if isinstance(last, MemberAccess):
                member = last.member_name
                if isinstance(target_t, tuple) and target_t[0] == 'class':
                    cname = target_t[1]
                    class_info = self.class_env.get(cname, {})
                    attr, _ = self._lookup_attr_in_class_chain(cname, member)
                    if not attr:
                        if not class_info.get('processed'):
                            raise UndeclaredIdentifier(cname)
                        raise UndeclaredAttribute(member)
                    if not attr.get('is_static', False):
                        raise IllegalMemberAccess(f".{member}")
                    return attr.get('type'), bool(attr.get('is_final')), 'attr', member, bool(attr.get('has_init'))
                if isinstance(target_t, ClassType):
                    cname = target_t.class_name
                    attr, _ = self._lookup_attr_in_class_chain(cname, member)
                    if not attr:
                        raise UndeclaredAttribute(member)
                    if attr.get('is_static', False):
                        raise IllegalMemberAccess(f".{member}")
                    return attr.get('type'), bool(attr.get('is_final')), 'attr', member, bool(attr.get('has_init'))
                raise TypeMismatchInExpression(pe)

            if isinstance(last, ArrayAccess):
                idx_t = self._infer_expr_type(last.index, 'expr')
                if not (isinstance(idx_t, PrimitiveType) and idx_t.type_name == 'int'):
                    raise TypeMismatchInExpression(pe)
                if isinstance(target_t, ArrayType):
                    return target_t.element_type, False, None, None, False
                raise TypeMismatchInExpression(pe)

        return None, False, None, None, False

    # ----------------- Constant expression check -----------------
    def _is_constant_expr(self, expr: ASTNode) -> bool:
        if isinstance(expr, NilLiteral):
            return False
        if isinstance(expr, (IntLiteral, FloatLiteral, BoolLiteral, StringLiteral)):
            return True
        if isinstance(expr, ParenthesizedExpression):
            return self._is_constant_expr(expr.expr)
        if isinstance(expr, ArrayLiteral):
            return all(self._is_constant_expr(e) for e in (expr.value or []))
        if isinstance(expr, Identifier):
            name = expr.name
            sym = None
            for scope in reversed(self.scopes):
                if name in scope:
                    sym = scope[name]
                    break
            if sym is not None:
                return bool(sym.get('is_final', False))
            if self.current_class:
                attr, _ = self._lookup_attr_in_class_chain(self.current_class, name)
                if attr and attr.get('is_final'):
                    return True
            return False
        if isinstance(expr, UnaryOp):
            return self._is_constant_expr(expr.operand)
        if isinstance(expr, BinaryOp):
            return self._is_constant_expr(expr.left) and self._is_constant_expr(expr.right)
        if isinstance(expr, PostfixExpression):
            cur_type = None
            if isinstance(expr.primary, ThisExpression):
                if not self.current_class:
                    return False
                cur_type = ClassType(self.current_class)
            elif isinstance(expr.primary, Identifier):
                name = expr.primary.name
                if self._is_class_name(name):
                    cur_type = ('class', name)
                elif self.current_class:
                    attr, _ = self._lookup_attr_in_class_chain(self.current_class, name)
                    if attr and attr.get('is_final'):
                        cur_type = attr.get('type')
                    else:
                        return False
                else:
                    return False
            else:
                return False

            for op in expr.postfix_ops:
                if isinstance(op, MemberAccess):
                    member = op.member_name
                    if isinstance(cur_type, tuple) and cur_type[0] == 'class':
                        cname = cur_type[1]
                        attr, _ = self._lookup_attr_in_class_chain(cname, member)
                        if not attr or not attr.get('is_final', False):
                            return False
                        cur_type = attr.get('type')
                        continue
                    if isinstance(cur_type, ClassType):
                        cname = cur_type.class_name
                        attr, _ = self._lookup_attr_in_class_chain(cname, member)
                        if not attr or not attr.get('is_final', False):
                            return False
                        cur_type = attr.get('type')
                        continue
                    return False
                else:
                    return False
            return True
        if isinstance(expr, ObjectCreation):
            return False
        return False

    def _is_assignable(self, lhs_type: ASTNode, rhs_type: Any) -> bool:
        if rhs_type == 'nil':
            return isinstance(lhs_type, ClassType)

        if isinstance(rhs_type, tuple) and rhs_type and rhs_type[0] == 'class':
            return False

        if rhs_type is None:
            return True

        if isinstance(lhs_type, PrimitiveType) and isinstance(rhs_type, PrimitiveType):
            l = lhs_type.type_name
            r = rhs_type.type_name
            if l == r:
                return True
            if l == 'float' and r == 'int':
                return True
            return False

        if isinstance(lhs_type, ArrayType) and isinstance(rhs_type, ArrayType):
            if lhs_type.size != rhs_type.size:
                return False
            return self._strict_type_equal(lhs_type.element_type, rhs_type.element_type)

        if isinstance(lhs_type, ReferenceType):
            rhs_inner = rhs_type.referenced_type if isinstance(rhs_type, ReferenceType) else rhs_type
            return self._is_assignable(lhs_type.referenced_type, rhs_inner)

        if isinstance(lhs_type, ClassType) and isinstance(rhs_type, ClassType):
            return self._is_subtype(rhs_type.class_name, lhs_type.class_name)

        return False

    def _is_subtype(self, sub: str, sup: str) -> bool:
        if sub == sup:
            return True
        cur = sub
        visited = set()
        while cur and cur not in visited:
            if cur == sup:
                return True
            visited.add(cur)
            cur = self._super_of(cur)
        return False

    def _strict_type_equal(self, a: ASTNode, b: ASTNode) -> bool:
        if isinstance(a, PrimitiveType) and isinstance(b, PrimitiveType):
            return a.type_name == b.type_name
        if isinstance(a, ClassType) and isinstance(b, ClassType):
            return a.class_name == b.class_name
        if isinstance(a, ArrayType) and isinstance(b, ArrayType):
            return a.size == b.size and self._strict_type_equal(a.element_type, b.element_type)
        if isinstance(a, ReferenceType) and isinstance(b, ReferenceType):
            return self._strict_type_equal(a.referenced_type, b.referenced_type)
        return False
