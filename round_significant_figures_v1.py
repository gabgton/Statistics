# takes floats (mean, error) in input
# gives float in output

def round_sign_figs(val,err):
    j = 0
    for cifra in str(err):
        if cifra.isdigit():
            if cifra == '0':
                j += 1
            else:
                break
    cifre_val = str(val).replace('.', '')
    cifre_err = str(err).replace('.', '')
    new_err = cifre_err[j:]
    new_val = cifre_val[j:]
    #print (({new_val} \pm {new_err}))
    return new_val, new_err
