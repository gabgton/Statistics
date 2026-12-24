def round_sign_figs(val, err):
    j = 1
    cifre_err = format(err, 'f')

    for cifra in cifre_err.split('.')[1]:
        if cifra == '0':
            j += 1
        else:
            break


    cifre_err = format(err, 'f').split('.')
    cifre_val = format(val, 'f').split('.')

    new_val = cifre_val[0] + '.' + cifre_val[1][:j]
    new_err = cifre_err[0] + '.' + cifre_err[1][:j]

    print(f'({new_val} ± {new_err})')
    return new_val, new_err


round_sign_figs(5.67590, 0.000043)