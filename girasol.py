import turtle

def dibujar_petalo(t):
    t.color("black", "#FFD700")  # Color dorado para los pétalos
    t.begin_fill()
    t.circle(100, 60)
    t.left(120)
    t.circle(100, 60)
    t.end_fill()

def dibujar_girasol():
    # Configuración de la ventana
    window = turtle.Screen()
    window.bgcolor("black")
    window.title("Un detalle para Mariel")
    
    flor = turtle.Turtle()
    flor.speed(0) # Velocidad máxima para que no tarde mucho
    
    # 1. Dibujar los pétalos del girasol
    flor.penup()
    flor.goto(0, -10)
    flor.pendown()
    for i in range(18):
        dibujar_petalo(flor)
        flor.left(20)

    # 2. Dibujar el centro (semillas)
    flor.penup()
    flor.goto(0, -20) 
    flor.pendown()
    flor.color("#5B3A29") # Color café oscuro
    flor.begin_fill()
    flor.circle(40)
    flor.end_fill()

    # 3. Escribir el mensaje especial
    flor.penup()
    flor.goto(0, -180) # Lo ponemos bien abajo de la flor
    flor.color("white")
    # Puedes cambiar "Arial" por "Brush Script MT" si quieres letra cursiva
    flor.write("Para la hermosa Mariel", align="center", font=("Arial", 26, "bold italic"))

    # Ocultar la flecha y mantener la ventana abierta
    flor.hideturtle()
    print("¡Dibujo terminado!")
    window.exitonclick()

# Iniciar el programa
if __name__ == "__main__":
    dibujar_girasol()