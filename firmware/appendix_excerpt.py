# Transcribed from the Safe Ski report appendix (visible lines 9-76).
# The first eight lines are missing; this excerpt is not standalone firmware.
# The report credits Fyelic-micropython, Adafruit Learning System, and Claude.com.

# Sensor 1 (your original pins)
trigger1 = Pin(3, Pin.OUT)
echo1 = Pin(2, Pin.IN)

# Sensor 2 (change these to match your wiring)
trigger2 = Pin(5, Pin.OUT)
echo2 = Pin(4, Pin.IN)

# NeoPixel strip
NUM_PIXELS = 8
np = neopixel.NeoPixel(Pin(0), NUM_PIXELS)

RED = (255, 0, 0)
GREEN = (0, 255, 25)
YELLOW = (255, 255, 0)

# Define distance
def get_distance(trigger, echo):
    """Return distance in cm, or None if no echo came back."""
    # Send a 10 microsecond pulse from the trigger pin
    trigger.low()
    utime.sleep_us(2)
    trigger.high()
    utime.sleep_us(10)
    trigger.low()

    # Measure how long the echo pin stays high (30 ms timeout ~ 5 m range)
    duration = time_pulse_us(echo, 1, 30000)
    if duration < 0:          # Timed out: nothing in range
        return None

    # Speed of sound is 0.0343 cm/us, divide by 2 for the round trip
    return (duration * 0.0343) / 2

# Define colors in certain range
def set_color(color):
    for i in range(NUM_PIXELS):
        np[i] = color
    np.write()

# Define object distance
def sees_object(distance):
    return distance is not None and distance < DETECT_DISTANCE_CM


set_color(RED)  # Start red
yellow_latched = False  # Becomes True once sensor 2 detects, stays True until sensor 1 detects

while True:
    d1 = get_distance(trigger1, echo1)
    utime.sleep_ms(60)          # Short gap so the two sensors don't hear each other's echoes
    d2 = get_distance(trigger2, echo2)

    print("Sensor 1:", d1, "cm | Sensor 2:", d2, "cm")

    if sees_object(d1):
        yellow_latched = False  # Sensor 1 clears the yellow
        set_color(GREEN)
    else:
        if sees_object(d2):
            yellow_latched = True  # Sensor 2 turns yellow on and it stays on

        if yellow_latched:
            set_color(YELLOW)
        else:
            set_color(RED)

    utime.sleep_ms(100)
