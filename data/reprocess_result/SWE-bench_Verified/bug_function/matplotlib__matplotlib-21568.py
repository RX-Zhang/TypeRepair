def _wrap_in_tex(text):
    p = '([a-zA-Z]+)'
    ret_text = re.sub(p, '}$\\1$\\\\mathdefault{', text)
    ret_text = '$\\mathdefault{' + ret_text.replace('-', '{-}') + '}$'
    ret_text = ret_text.replace('$\\mathdefault{}$', '')
    return ret_text