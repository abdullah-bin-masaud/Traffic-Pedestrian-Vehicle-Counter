"""
Tripwire Line Crossing Detection Module.
Detects when tracked object centroids transition across a configured line.
"""
class TripwireCounter:
    def __init__(self, line_y: int):
        self.line_y = line_y
        self.counted_ids = set()
        self.previous_positions = {}  # ID -> prev_y
        self.in_count = 0
        self.out_count = 0

    def process(self, objects: dict):
        """Monitors positions relative to virtual tripwire line."""
        for object_id, centroid in objects.items():
            curr_y = centroid[1]
            prev_y = self.previous_positions.get(object_id, curr_y)

            if object_id not in self.counted_ids:
                # Downward crossing (Entering)
                if prev_y < self.line_y and curr_y >= self.line_y:
                    self.in_count += 1
                    self.counted_ids.add(object_id)
                # Upward crossing (Exiting)
                elif prev_y > self.line_y and curr_y <= self.line_y:
                    self.out_count += 1
                    self.counted_ids.add(object_id)

            self.previous_positions[object_id] = curr_y

        # Clean up stale IDs
        active_ids = set(objects.keys())
        self.previous_positions = {k: v for k, v in self.previous_positions.items() if k in active_ids}

        return self.in_count, self.out_count
