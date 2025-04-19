from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def calculadora():
    return render_template("calculadora.html")

@app.route("/calcular", methods=['POST'])
def calcular():
    if request.method == 'POST':
        num1_str = request.form.get('num1')
        num2_str = request.form.get('num2')
        operacao = request.form.get('operacao') # Obtém a operação selecionada

        if num1_str and num2_str and operacao:
            try:
                num1 = float(num1_str)
                num2 = float(num2_str)

                resultado = None
                operador_simbolo = ""

                if operacao == "somar":
                    resultado = num1 + num2
                    operador_simbolo = "+"

                elif operacao == "subtrair":
                    resultado = num1 - num2
                    operador_simbolo = "-"

                elif operacao == "multiplicar":
                    resultado = num1 * num2
                    operador_simbolo = "*"

                elif operacao == "dividir":
                    if num2 != 0:
                        resultado = num1 / num2
                        operador_simbolo = "/"

                    else:
                        operador_simbolo = "/"
                        return render_template("resultado.html", num1=num1, num2=num2, operador_simbolo=operador_simbolo, resultado="Divisão por zero não é permitida!")
                    
                else:
                   return "Operação inválida!"
                
                return render_template("resultado.html", num1=num1, num2=num2,  operador_simbolo=operador_simbolo, resultado=resultado)
                
            except ValueError:
                return "Por favor, digite números válidos"
            
        else:
            return "Por favor. preencha todos os campos e selecione uma operação."
        
    else:
        return "Este endpoint aceita apenas requisições POST"


if __name__ == "__main__":
    app.run(debug=True)
