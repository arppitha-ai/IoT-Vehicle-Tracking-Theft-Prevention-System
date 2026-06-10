#include <WiFi.h>

const char* ssid = "YOUR_WIFI_NAME";
const char* password = "YOUR_WIFI_PASSWORD";

float latitude = 8.5241;
float longitude = 76.9366;

const float HOME_LAT = 8.5241;
const float HOME_LON = 76.9366;

void setup()
{
    Serial.begin(115200);

    WiFi.begin(ssid, password);

    Serial.println("Connecting to WiFi...");

    while (WiFi.status() != WL_CONNECTED)
    {
        delay(1000);
        Serial.print(".");
    }

    Serial.println("\nWiFi Connected");
}

void loop()
{
    float distance =
        abs(latitude - HOME_LAT) +
        abs(longitude - HOME_LON);

    Serial.println("Vehicle Status");

    Serial.print("Latitude : ");
    Serial.println(latitude, 6);

    Serial.print("Longitude: ");
    Serial.println(longitude, 6);

    if (distance > 0.003)
    {
        Serial.println("THEFT ALERT");
    }
    else
    {
        Serial.println("SAFE");
    }

    Serial.print("Google Maps: ");
    Serial.print("https://www.google.com/maps?q=");
    Serial.print(latitude, 6);
    Serial.print(",");
    Serial.println(longitude, 6);

    Serial.println("----------------------");

    latitude += 0.0005;
    longitude += 0.0005;

    delay(5000);
}