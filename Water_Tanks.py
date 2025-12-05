from datetime import datetime

class Tank:
    def __init__(self, name: str, capacity: float):
        self.name = name
        self.capacity = capacity
        self.volume_water_in_tank = 0
        self.history = []

    def pour_water(self, volume: float):
        success = (volume > 0
                   and self.volume_water_in_tank + volume <= self.capacity
                )

        if success:
            
            self.volume_water_in_tank += volume
            
        self.log('pour_water', volume, success)

        return success

    def pour_out_water(self, volume: float):
        success = (volume > 0
                   and volume <= self.volume_water_in_tank
                )
        
        if success:

            self.volume_water_in_tank -= volume

        self.log('pour_out_water', volume, success)
        
        return success
    
    def transfer_water_in(self, other_tank: "Tank", volume: float):
        "from other to self"

        success = (volume > 0 
                   and volume <= other_tank.volume_water_in_tank
                   and self.volume_water_in_tank + volume <= self.capacity
                )

        if success:
            
            self.volume_water_in_tank += volume
            other_tank.volume_water_in_tank -= volume
        
            self.log('transfer_water', volume, success)
            other_tank.log('transfer_water', volume, success)

            return success

    def transfer_water_out(self, other_tank: "Tank", volume: float):
        "from self to other"

        success = (volume > 0 
                and volume <= self.volume_water_in_tank
                and other_tank.volume_water_in_tank + volume <= other_tank.capacity
        )
        
        if success:
    
            self.volume_water_in_tank -= volume
            other_tank.volume_water_in_tank += volume
        
        self.log('transfer_water', volume, success)
        other_tank.log('transfer_water', volume, success)
        
        return success

    def free_space(self):
        return self.capacity - self.volume_water_in_tank

    def is_empty(self):
        return self.volume_water_in_tank == 0

    def is_full(self):
        return self.volume_water_in_tank == self.capacity

    def log(self, operation: str, volume: float, success: bool) -> None:
        '''Record an event in the tank.''' 
        
        current_timestamp = datetime.now()
        self.history.append({
            'date': current_timestamp.date(),
            'time': f'{current_timestamp.hour}:{current_timestamp.minute}',
            'operation' : operation,
            'tank': self.name,
            'volume': volume,
            'success': success
        })

class Storage:
    def __init__(self, tanks: list[Tank]):
        self.tanks = tanks
    
    def failed_operation(self):
        
        failed_op = {}
        for tank in self.tanks:
            for event in tank.history:
                if not event['success']:
                    failed_op[tank.name] = failed_op.get(tank.name, 0) + 1
                
        if not failed_op:
            return None

        most_failed_tank = max(failed_op, key=failed_op.get)
        max_failed_count = failed_op[most_failed_tank]

        return most_failed_tank, max_failed_count
    
    def most_type_operation(self, type_operation: str):
        type_op = {}

        for tank in self.tanks:
            for event in tank.history:
                if event['operation'] == type_operation:
                    type_op[tank.name] = type_op.get(tank.name, 0) + 1

        if not type_op:
            return None
        
        most_op_type = max(type_op, key=type_op.get)
        max_op_type = type_op[most_op_type]

        return most_op_type, max_op_type
    
    def check_state(self, tank_name: str):

        tank = next((t for t in self.tanks if t.name == tank_name), None)
        if not tank:
            return None
        
        calculated = 0
        for event in tank.history:
            if not event["success"]:
                continue

            match event["operation"]:
                case "pour_water":
                    calculated += event["volume"]
                case "pour_out_water":
                    calculated -= event["volume"]
                case "transfer_in":
                    calculated += event["volume"]
                case "transfer_out":
                    calculated -= event["volume"]

        return calculated == tank.volume_water_in_tank