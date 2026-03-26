import socket
import logging
import json

# -----------------------------
# CONFIGURATION
# -----------------------------
HOST = "127.0.0.1"
PORT = 9999
BUFFER_SIZE = 4096

# -----------------------------
# LOGGING SETUP
# -----------------------------
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# -----------------------------
# MAIN SERVER CLASS
# -----------------------------
class IntrusionDetectionServer:

    def __init__(self, host, port):
        self.host = host
        self.port = port
        self.sock = None

    def start_server(self):
        try:
            self.sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            self.sock.bind((self.host, self.port))

            logger.info(f"Listening for alerts on {self.host}:{self.port} ...")

            self.receive_loop()

        except Exception as e:
            logger.error(f"Socket error: {e}")

    def receive_loop(self):
        while True:
            try:
                data, addr = self.sock.recvfrom(BUFFER_SIZE)

                print("\n==============================")
                print("🚨 ALERT RECEIVED 🚨")
                print("==============================")
                print(f"From IP: {addr[0]}")
                print(f"Port   : {addr[1]}")
                print(f"Raw    : {data}")

                try:
                    decoded = data.decode()
                    print(f"Message: {decoded}")

                    # Convert to structured JSON (for project demo)
                    alert_data = {
                        "source_ip": addr[0],
                        "source_port": addr[1],
                        "alert_message": decoded
                    }

                    print("\nParsed JSON:")
                    print(json.dumps(alert_data, indent=4))

                except:
                    print("⚠ Could not decode message")

            except Exception as e:
                logger.error(f"Processing error: {e}")

# -----------------------------
# RUN PROGRAM
# -----------------------------
if __name__ == "__main__":
    server = IntrusionDetectionServer(HOST, PORT)
    server.start_server()