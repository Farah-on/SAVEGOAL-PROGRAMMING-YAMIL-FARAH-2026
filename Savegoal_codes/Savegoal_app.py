import logging
import os
 
# ---------------------------------------------------------
# CONFIGURACIÓN DEL LOGGING
# ---------------------------------------------------------
 
os.makedirs("Logs", exist_ok=True)

logging.basicConfig(
    filename="Logs/app.log",
    level=logging.INFO,
    format="%(asctime)s - [%(levelname)s] %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)
 
#INPUT
try:
    product_price = float(input("Precio del producto: "))
    daily_savings_goal = float(input("Meta de ahorro diario: "))
    daily_expenses = float(input("Gastos diarios: "))
    total_money_saved = float(input("Dinero total ahorrado: "))
    extra_spending = float(input("Gasto extra: "))
    days_passed = int(input("Días transcurridos: "))
    bonus_saving = float(input("Ahorro extra (bono): "))
    notification_frequency = input("Frecuencia de notificaciones: ")
    savings_goal_theme = input("Tema de la meta de ahorro: ")
    logging.info(
        f"User input received — product_price={product_price}, "
        f"daily_savings_goal={daily_savings_goal}, total_money_saved={total_money_saved}"
    )
except ValueError as e:
    logging.error(f"Invalid input: {e}")
    raise SystemExit("Entrada inválida. Verifica que los montos sean números.")
 
#PROCESS
try:
    remaining_money = product_price - total_money_saved
    estimated_days = remaining_money / daily_savings_goal
    estimated_months = estimated_days / 30
    savings_progress = (total_money_saved / product_price) * 100
    logging.info(
        f"Initial calculation done — remaining_money={remaining_money}, "
        f"estimated_days={estimated_days:.2f}, savings_progress={savings_progress:.2f}%"
    )
    if daily_expenses > daily_savings_goal:
        logging.warning(
            f"Daily expenses ({daily_expenses}) exceed daily savings goal "
            f"({daily_savings_goal}) — goal may not be realistic"
        )
except ZeroDivisionError as e:
    logging.error(f"Division by zero during initial calculation: {e}")
    raise SystemExit("daily_savings_goal o product_price no pueden ser 0.")
 
#EXTRA SPENDING
gasto_extra = input("¿El usuario gastó dinero extra? (s/n): ")
if gasto_extra.lower() == "s":
    remaining_money = remaining_money + extra_spending
    try:
        estimated_days = remaining_money / daily_savings_goal
        estimated_months = estimated_days / 30
        logging.info(f"Extra spending applied — new remaining_money={remaining_money}")
    except ZeroDivisionError as e:
        logging.error(f"Division by zero after extra spending: {e}")
        raise SystemExit("daily_savings_goal no puede ser 0.")
 
#BONUS SAVINGS
ahorro_bono = input("¿El usuario ahorró dinero extra (bono)? (s/n): ")
if ahorro_bono.lower() == "s":
    total_money_saved = total_money_saved + bonus_saving
    remaining_money = product_price - total_money_saved
    try:
        savings_progress = (total_money_saved / product_price) * 100
        estimated_days = remaining_money / daily_savings_goal
        estimated_months = estimated_days / 30
        logging.info(
            f"Bonus saving applied — total_money_saved={total_money_saved}, "
            f"savings_progress={savings_progress:.2f}%"
        )
    except ZeroDivisionError as e:
        logging.error(f"Division by zero after bonus saving: {e}")
        raise SystemExit("product_price o daily_savings_goal no pueden ser 0.")
 
#NOTIFICATIONS AND REMINDERS
if estimated_days > 0:
    print("Keep saving! You are getting closer to your goal.")
    logging.info("Reminder notification shown to user")
 
#GOAL MANAGEMENT
cambia_precio = input("¿El usuario cambió el precio del producto? (s/n): ")
if cambia_precio.lower() == "s":
    try:
        nuevo_precio = float(input("Nuevo precio del producto: "))
        product_price = nuevo_precio
        remaining_money = product_price - total_money_saved
        estimated_days = remaining_money / daily_savings_goal
        estimated_months = estimated_days / 30
        logging.info(f"Product price updated — new product_price={product_price}")
    except ValueError as e:
        logging.error(f"Invalid new product price entered: {e}")
        print("Precio inválido, no se actualizó.")
    except ZeroDivisionError as e:
        logging.error(f"Division by zero after price update: {e}")
        raise SystemExit("daily_savings_goal no puede ser 0.")
 
#CUSTOMIZATION OPTIONS
user_preferences = notification_frequency
user_preferences = savings_goal_theme
# STORE user_preferences
print(f"Preferencias guardadas: {user_preferences}")
logging.info(f"User preferences saved — theme='{savings_goal_theme}', frequency='{notification_frequency}'")
 
#MOTIVATION FEATURES
if savings_progress >= 25:
    print("25% of your goal completed!")
    logging.info("Motivation milestone reached: 25%")
if savings_progress >= 50:
    print("Halfway to your goal!")
    logging.info("Motivation milestone reached: 50%")
 
#SAVING RECOMMENDATIONS
if estimated_days > 180:
    recommended_saving = remaining_money / 90
    print(recommended_saving)
    logging.info(f"Long-term goal detected — recommended_saving={recommended_saving:.2f}")
 
#MULTIPLE SAVINGS GOALS
goal_list = []
nueva_meta = input("¿El usuario quiere una nueva meta? (s/n): ")
if nueva_meta.lower() == "s":
    new_goal = input("Nombre de la nueva meta: ")
    goal_list.append(new_goal)
    logging.info(f"New savings goal created: '{new_goal}'")
print(goal_list)
 
#OUTPUT
print("Dinero total ahorrado:", total_money_saved)
print("Dinero restante:", remaining_money)
print("Días estimados:", estimated_days)
print("Meses estimados:", estimated_months)
print("Progreso de ahorro:", savings_progress)
print("Días transcurridos:", days_passed)
print("Gasto extra:", extra_spending)
print("Ahorro extra (bono):", bonus_saving)
logging.info("Session finished — output displayed to user")