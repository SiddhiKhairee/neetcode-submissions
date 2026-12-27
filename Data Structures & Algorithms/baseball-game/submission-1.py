class Solution:
    def calPoints(self, operations: List[str]) -> int:

        # make a stack called record
        record = []

        for operation in operations:

            if operation == '+':
                record.append(record[-1] + record[-2])

            elif operation == 'D':
                record.append(record[-1]*2)

            elif operation == 'C':
                record.pop()

            else:
                record.append(int(operation))

        if record:
            return sum(record)
        else:
            return 0
        