'''
Name of the Module:- format_module.py
Functions :- sweetgrid(list of tuples, cursor)
'''

'''
This funciton will take data and cursor as parameter
and will display the data in tabular form
'''

def sweetgrid(data,mycur):
    
        columns = []
        for desc in mycur.description:
            columns.append(desc[0].title())

        widths = []
        for i in range(len(columns)):
            max_length = 0
            for row in data:
                max_length = max(max_length, len(str(row[i])))
                
            widths.append(max_length)
         
        for i in range(len(columns)):
            widths[i] = max(widths[i], len(columns[i]))
        
        fmt = '|'+'|'.join(f'%-{w}s' for w in widths)+'|'
        separator = '+' + '+'.join('-' * w for w in widths) + '+'

        print(separator)
        print(fmt % tuple(columns))
        print(separator)

        for row in data:
            print(fmt% tuple(row))
            print(separator)
    
