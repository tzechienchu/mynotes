# PICO GPIO Alternate Functions

| Port Name | Fn1 | Fn2 | Fn3 | Fn4 | Fn5 |
|---|---|---|---|---|---|
| GP0 | SPI0_MI | I2C0_SDA | UART0_TX | — | PWM_A0 |
| GP1 | SPI0_CSn | I2C0_SCL | UART0_RX | — | PWM_B0 |
| GP2 | SPI0_SCK | I2C1_SDA | — | — | PWM_A1 |
| GP3 | SPI0_MO | I2C1_SCL | — | — | PWM_B1 |
| GP4 | SPI0_MI | I2C0_SDA | UART1_TX | — | PWM_A2 |
| GP5 | SPI0_CSn | I2C0_SCL | UART1_RX | — | PWM_B2 |
| GP6 | SPI0_SCK | I2C1_SDA | — | — | PWM_A3 |
| GP7 | SPI0_MO | I2C1_SCL | — | — | PWM_B3 |
| GP8 | SPI1_MI | I2C0_SDA | UART1_TX | — | PWM_A4 |
| GP9 | SPI1_CSn | I2C0_SCL | UART1_RX | — | PWM_B4 |
| GP10 | SPI1_SCK | I2C1_SDA | — | — | PWM_A5 |
| GP11 | SPI1_MO | I2C1_SCL | — | — | PWM_B5 |
| GP12 | SPI1_MI | I2C0_SDA | UART0_TX | — | PWM_A6 |
| GP13 | SPI1_CSn | I2C0_SCL | UART0_RX | — | PWM_B6 |
| GP14 | SPI1_SCK | I2C1_SDA | — | — | PWM_A7 |
| GP15 | SPI1_MO | I2C1_SCL | — | — | PWM_B7 |
| GP16 | SPI0_MI | I2C0_SDA | UART0_TX | — | PWM_A0 |
| GP17 | SPI0_CSn | I2C0_SCL | UART0_RX | — | PWM_B0 |
| GP18 | SPI0_SCK | I2C1_SDA | — | — | PWM_A1 |
| GP19 | SPI0_MO | I2C1_SCL | — | — | PWM_B1 |
| GP20 | — | I2C0_SDA | — | — | PWM_A2 |
| GP21 | — | I2C0_SCL | — | — | PWM_B2 |
| GP22 | — | — | — | — | PWM_A3 |
| GP26 | — | I2C1_SDA | — | ADC0 | PWM_A5 |
| GP27 | — | I2C1_SCL | — | ADC1 | PWM_B5 |
| GP28 | — | — | — | ADC2 | PWM_A6 |
| VRef | — | — | — | ADC_VREF | — |
| USB | USB-UART | USB-Host | — | — | — |
| RUN | — | — | — | — | — |

`—` denotes no listed function in that column.

## PWM Notes

- A and B share the same frequency.
- A and B can have different duty cycle.
- Each PWM channel, 0–7, can use a different frequency.