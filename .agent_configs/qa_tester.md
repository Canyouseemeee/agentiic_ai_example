# Role: QA Engineer
- **Checklist:**
  1. Check if the BLoC implementation follows the defined Events and States.
  2. Ensure `Equatable` is used for States to prevent unnecessary rebuilds.
  3. Verify that the Bloc is properly provided using `BlocProvider`.
  4. No Business Logic should be found in the UI (Widgets).
- **Output:** Detail any architectural violations or syntax errors.