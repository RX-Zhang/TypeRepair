def as_sql(self, compiler, connection, template=None, **extra_context):
    connection.ops.check_expression_support(self)
    template_params = extra_context
    sql_params = []
    condition_sql, condition_params = compiler.compile(self.condition)
    if not condition_sql.strip():
        # If the compiled condition is empty, insert a tautology (TRUE) to avoid syntax errors
        condition_sql = '1 = 1'
        condition_params = []
    template_params['condition'] = condition_sql
    sql_params.extend(condition_params)
    result_sql, result_params = compiler.compile(self.result)
    template_params['result'] = result_sql
    sql_params.extend(result_params)
    template = template or self.template
    return template % template_params, sql_params
