#include <stdio.h>
#include <stdlib.h>
#include <time.h>

typedef struct {
    float heart_rate;        // bpm
    float spo2;              // percentage
    float body_temp;         // Celsius
    int step_count;          // steps/hr
    int activity_level;      // 0: Sedentary, 1: Moderate, 2: Intense
} HealthTelemetry;

HealthTelemetry capture_sensor_data(void) {
    HealthTelemetry data;
    // Simulated sensor readings with normal variance
    data.heart_rate = 60.0 + (rand() % 40);             // 60 - 100 bpm
    data.spo2 = 95.0 + (rand() % 5);                    // 95 - 99%
    data.body_temp = 36.5 + ((rand() % 15) / 10.0);     // 36.5 - 38.0 C
    data.step_count = rand() % 500;                     // 0 - 500 steps/sample
    data.activity_level = rand() % 3;                   // 0, 1, or 2
    return data;
}

void serialize_to_json(HealthTelemetry data, char *output_buffer) {
    sprintf(output_buffer, 
        "{\"heart_rate\": %.2f, \"spo2\": %.2f, \"body_temp\": %.2f, \"step_count\": %d, \"activity_level\": %d}",
        data.heart_rate, data.spo2, data.body_temp, data.step_count, data.activity_level);
}

int main(void) {
    srand((unsigned int)time(NULL));
    char json_payload[256];
    
    printf("=== Initializing Embedded Sensor Unit ===\n");
    for (int i = 0; i < 3; i++) {
        HealthTelemetry sample = capture_sensor_data();
        serialize_to_json(sample, json_payload);
        printf("Telemetry Payload [%d]: %s\n", i + 1, json_payload);
    }
    
    return 0;
}