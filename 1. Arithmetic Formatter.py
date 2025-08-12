## Arithmetic Formatter

test = ['23 + 200']


def ArithmeticFormatter(string_list, printer):        

    final_top_line = ''
    final_middle_line = ''
    final_dashed_line = ''
    final_bottom_line = ''

    for string in string_list:

        if len(string_list) > 5:
            print('ERROR: Too many problems')
            break
        
        split_string = string.split()

        if split_string[1].strip() != "+" and split_string[1].strip() != "-":
                print("ERROR: Operator must be '+' or '-'")
                break

        else:

            try:
                first_number = int(split_string[0])
                second_number = int(split_string[2])
                operator = split_string[1]

            except:
                print('ERROR: Numbers must only contain digits')

            if len(str(first_number)) > len(str(second_number)):
                maximum_length = len(str(first_number))

            elif len(str(second_number)) > len(str(first_number)):
                maximum_length = len(str(second_number))

            else:
                maximum_length = len(str(second_number))

            if operator == '+':
                result = first_number + second_number
            elif operator == '-':
                result = first_number - second_number
            else:
                print("ERROR: Operator must be '+' or '-'")

            dashes = maximum_length + 2
            
            top_line = str(first_number).rjust(dashes)
            middle_line = operator + str(second_number).rjust(dashes-1)
            dashed_line = dashes * "-"
            bottom_line = str(result).rjust(dashes)

            if final_top_line == '':
                final_top_line = final_top_line + top_line
                final_middle_line = final_middle_line + middle_line
                final_dashed_line = final_dashed_line + dashed_line
                final_bottom_line = final_bottom_line + bottom_line
                
            else:
                final_top_line = final_top_line + '    ' + top_line
                final_middle_line = final_middle_line + '    ' + middle_line
                final_dashed_line = final_dashed_line + '    ' + dashed_line
                final_bottom_line = final_bottom_line + '    ' + bottom_line

    if printer == True:
        print(final_top_line)
        print(final_middle_line)
        print(final_dashed_line)
        print(final_bottom_line)
                
ArithmeticFormatter(test, True)



                

                
            
        

