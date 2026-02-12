
// By the Grace of Almighty-Succeed
// Stepper Motor Driver Connection
// pul + to +5Volt
// dir + to +5 VOlt
// Enable - to ground

// pul - controls rotation- pin9
// dir - controls direction- pin7
// Enable +  inverted Enable- pin6
// Learn how to and set the Dip switches of Stepper Motor driver according to the table on the device
// I supplied 12 Volt DC to the stepper motor driver

int pa=9,dir_1=7,inv_en_1=6; //pd=positive digital, pa=positive analog(pwm)
int command,time_=200; // ms
int max_speed=200, baud=9600; // 8 bit PWM


void setup() {
  pinMode(pa, OUTPUT);
  pinMode(dir_1, OUTPUT);
  pinMode(inv_en_1, OUTPUT);
  TCCR2B=TCCR2B & B11111000 | B00000011; // 980 Hz
  analogWrite(pa,0);  //pwm
  digitalWrite(dir_1,LOW); // direction
  digitalWrite(inv_en_1,LOW); // invert enable


  Serial.begin(baud);
}
void loop() {
  while(!Serial.available()){}
  command=Serial.readString().toInt();
  delay(time_);
  if (command==0){
    analogWrite(pa,0);
    delay(time_);
    }

  else if (command==1){
    digitalWrite(dir_1,LOW);
    analogWrite(pa,max_speed);
    }
  
  else if (command==2){
    digitalWrite(dir_1,HIGH);
    analogWrite(pa,max_speed);
    } 

 // for (int i = 0; i <= 255; i++) {
   // analogWrite(pin1, 200);
    //delay(1);
    //analogWrite(pin1, 0);
    //delay(1);
  //}
  
}


// https://forum.arduino.cc/t/mega-2560-pwm-frequency/71434/2
// The frequency at Pin 5 and Pin 6 is 980Hz.
// The frequency at pin9, pin10, pin11, and pin3 is 490Hz.

//timer 0 (controls pin 13, 4);
//timer 1 (controls pin 12, 11);
//timer 2 (controls pin 10, 9);
//timer 3 (controls pin 5, 3, 2);
//timer 4 (controls pin 8, 7, 6);
//* the value of variable TCCRnB, where ‘n’ is the number of register.
//So, if we want to change the PWM frequency of pins 10 and 9, we will have to act on TCCR2B .
//* The TCCRnB is a 8 bit number. The first three bits (from right to left!) are called CS02, CS01, CS00, 
//and they are the bits we have to change.
//Those bits in fact represent an integer number (from 0 to 7) called ‘prescaler’ , 
//that Arduino uses to generate the frequency for PWM.
// * First of all, we have to clear these three bits, i.e they must be all set to 0:
// int myEraser = 7; // this is 111 in binary and is used as an eraser
// TCCR2B &= ~myEraser; // this operation (AND plus NOT), set the three bits in TCCR2B to 0
// * now that CS02, CS01, CS00 are clear, we write on them a new value:
// int myPrescaler = 3; // this could be a number in [1 , 6]. In this case, 3 corresponds in binary to 011.
// TCCR2B |= myPrescaler; //this operation (OR), replaces the last three bits in TCCR2B with our new value 011
// * now we have a new PWM frequency on pin 9 and 10!
// prescaler = 1 —> PWM frequency is 31000 Hz
// prescaler = 2 —> PWM frequency is 4000 Hz
// prescaler = 3 —> PWM frequency is 490 Hz (default value)
// prescaler = 4 —> PWM frequency is 120 Hz
// prescaler = 5 —> PWM frequency is 30 Hz
// prescaler = 6 —> PWM frequency is <20 Hz
// (prescalers equal t 0 or 7 are useless).


//* Not Advisable
//Those prescaler values are good for all timers (TCCR1B, TCCR2B, TCCR3B, TCCR4B) except for timer 0 (TCCR0B). 
//function like delay() or millis() will continue to work but at a different timescale (quicker or slower!!!)
// In this case the values are:
// prescaler = 1 —> PWM frequency is 62000 Hz
// prescaler = 2 —> PWM frequency is 7800 Hz
// prescaler = 3 —> PWM frequency is 980 Hz (default value)
//prescaler = 4 —> PWM frequency is 250 Hz
// prescaler = 5 —> PWM frequency is 60 Hz
// prescaler = 6 —> PWM frequency is <20 Hz
// TCCR0B = TCCR0B & B11111000 | B00000001; in one line prescaler = 1

// https://www.arduino.cc/en/Tutorial/SecretsOfArduinoPWM
