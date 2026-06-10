import ast

# ... 

for cell in nb.cells:
    if cell.cell_type == 'code':
        tree = ast.parse(cell.source)
        exec(compile(tree, filename='<ast>', mode='exec'), mod.__dict__)