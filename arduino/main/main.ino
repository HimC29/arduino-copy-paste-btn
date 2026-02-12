const byte copyBtn = 2;
const byte pasteBtn = 3;
const byte terminalBtn = 4;
const byte selectAllBtn = 5;
const byte selectRBtn = 6;
const byte selectLBtn = 7;
const byte terminalLed = 8;

bool copyLast = HIGH;
bool pasteLast = HIGH;
bool terminalLast = HIGH;
bool selectAllLast = HIGH;
bool selectRLast = HIGH;
bool selectLLast = HIGH;

bool terminalMode = false;

// helper function to set INPUT_PULLUP
void setINPUT_PULLUP(byte pin) {
  pinMode(pin, INPUT_PULLUP);
}

// generic button check
bool checkButton(byte pin, bool &lastState) {
  bool state = digitalRead(pin);
  if(state == LOW && lastState == HIGH) {
    lastState = state;
    return true;
  }
  lastState = state;
  return false;
}

const int MAX_BUTTONS = 10; // adjust if you have more buttons

// Arrays to store state for each pin
unsigned long lastPress[MAX_BUTTONS] = {0};
unsigned long repeatTime[MAX_BUTTONS] = {0};
bool pressed[MAX_BUTTONS] = {false};

// Function to check button press with delayed repeat
bool buttonPressedWithRepeat(byte pin) {
  unsigned long now = millis();
  bool currentState = digitalRead(pin) == LOW;

  // Use pin as index (assumes pins are < MAX_BUTTONS)
  int idx = pin;

  if(currentState && !pressed[idx] && (now - lastPress[idx] > 20)) {
    // first press - reduced debounce time
    pressed[idx] = true;
    lastPress[idx] = now;
    repeatTime[idx] = now + 300; // 300ms delay before repeat starts
    return true;
  }
  else if(currentState && pressed[idx] && (now > repeatTime[idx])) {
    // auto repeat - faster repeat rate
    repeatTime[idx] = now + 40; // 40ms between repeats
    return true;
  }
  else if(!currentState && pressed[idx]) {
    // reset on release - explicit check
    pressed[idx] = false;
    lastPress[idx] = now; // update last press time to prevent immediate retrigger
  }

  return false;
}

void setup() {
  Serial.begin(115200);

  setINPUT_PULLUP(copyBtn);
  setINPUT_PULLUP(pasteBtn);
  setINPUT_PULLUP(terminalBtn);
  setINPUT_PULLUP(selectAllBtn);
  setINPUT_PULLUP(selectRBtn);
  setINPUT_PULLUP(selectLBtn);
  pinMode(terminalLed, OUTPUT);
}

void loop() {
  // check each button using the generic function
  if(checkButton(copyBtn, copyLast)) {
    Serial.println("copy");
  }
  else if(checkButton(pasteBtn, pasteLast)) {
    Serial.println("paste");
  }
  else if(checkButton(terminalBtn, terminalLast)) {
    terminalMode = !terminalMode;
    Serial.println(terminalMode ? "terminal on" : "terminal off");
    digitalWrite(terminalLed, terminalMode ? HIGH : LOW);
  }
  else if(checkButton(selectAllBtn, selectAllLast)) {
    Serial.println("select all");
  } 
  else if(buttonPressedWithRepeat(selectRBtn)) {
    Serial.println("select r");
  }
  else if(buttonPressedWithRepeat(selectLBtn)) {
    Serial.println("select l");
  }
}
