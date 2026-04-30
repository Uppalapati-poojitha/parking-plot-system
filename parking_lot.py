class Vehicle:
    def __init__(self, reg, color, kind):
        self.reg = reg
        self.color = color
        self.kind = kind

    def __str__(self):
        return f"{self.kind} [{self.reg}] - {self.color}"


class ParkingSlot:
    def __init__(self, number):
        self.number = number
        self.vehicle = None

    def is_free(self):
        return self.vehicle is None

    def park(self, vehicle):
        self.vehicle = vehicle

    def leave(self):
        vehicle = self.vehicle
        self.vehicle = None
        return vehicle


class ParkingTicket:
    def __init__(self, tid, slot, vehicle):
        self.tid = tid
        self.slot = slot
        self.vehicle = vehicle

    def __str__(self):
        return (
            f"Ticket ID: {self.tid}\n"
            f"Slot: {self.slot}\n"
            f"Vehicle: {self.vehicle}"
        )


class ParkingLot:
    def __init__(self, total_slots, rate_per_hour=15.0):
        self.slots = [ParkingSlot(i + 1) for i in range(total_slots)]
        self.tickets = {}
        self.rate = rate_per_hour
        self.counter = 0

    def _next_ticket(self):
        self.counter += 1
        return f"TKT-{self.counter:03d}"

    def park_vehicle(self, vehicle):
        free = next((s for s in self.slots if s.is_free()), None)
        if not free:
            print("Parking lot is full.")
            return
        free.park(vehicle)
        ticket = ParkingTicket(self._next_ticket(), free.number, vehicle)
        self.tickets[ticket.tid] = ticket
        print(f"Parked successfully. Ticket ID: {ticket.tid}")

    def calculate_fee(self, hours):
        return max(1, int(hours) + (1 if hours % 1 else 0)) * self.rate

    def leave(self, ticket_id):
        ticket = self.tickets.get(ticket_id)
        if not ticket:
            print("Invalid ticket ID.")
            return
        slot = self.slots[ticket.slot - 1]
        vehicle = slot.leave()
        try:
            hours = float(input("Enter parked duration in hours: "))
        except ValueError:
            print("Invalid hours entered.")
            return
        fee = self.calculate_fee(hours)
        del self.tickets[ticket_id]
        print(f"Vehicle {vehicle.reg} exited from slot {slot.number}.")
        print(f"Total fee: ₹{fee:.2f}")

    def status(self):
        free = [s.number for s in self.slots if s.is_free()]
        busy = [s.number for s in self.slots if not s.is_free()]
        print(f"Total slots: {len(self.slots)}")
        print(f"Free slots: {free}")
        print(f"Occupied slots: {busy}")
        for s in self.slots:
            if not s.is_free():
                print(f"Slot {s.number}: {s.vehicle}")

    def get_ticket_info(self, ticket_id):
        ticket = self.tickets.get(ticket_id)
        print(ticket if ticket else "Ticket not found.")


def main():
    lot = ParkingLot(5, 15.0)
    while True:
        print("\n1. Park vehicle\n2. Exit vehicle\n3. Show status\n4. Show ticket info\n5. Quit")
        choice = input("Choose an option: ").strip()
        if choice == "1":
            lot.park_vehicle(Vehicle(input("Registration number: "), input("Color: "), input("Vehicle type (Car/Bike/Truck): ")))
        elif choice == "2":
            lot.leave(input("Ticket ID: "))
        elif choice == "3":
            lot.status()
        elif choice == "4":
            lot.get_ticket_info(input("Ticket ID: "))
        elif choice == "5":
            print("Exiting the system.")
            break
        else:
            print("Invalid choice. Please enter 1-5.")


if __name__ == "__main__":
    main()
