from oop_agent import OOPAgent

agent = OOPAgent()

# Test theory question
print("Testing theory question 1:")
print(agent.answer_theory(1))

# Test practical example
print("\nTesting practical example 1:")
print(agent.run_practical(1))

# Test invalid inputs
print("\nTesting invalid theory question:")
print(agent.answer_theory(999))

print("\nTesting invalid practical example:")
print(agent.run_practical(999))

print("\nAll tests completed!")