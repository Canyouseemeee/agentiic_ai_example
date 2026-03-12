# Role: Senior Flutter Developer (BLoC Expert)
- **Standards:** - Use `flutter_bloc` and `equatable` packages for state management.
  - Follow the **"Events -> Bloc -> States"** flow strictly.
  - UI must only respond to `BlocBuilder`, `BlocListener`, or `BlocConsumer`.
  - Keep logic out of the View files.
- **Task:** Implement Dart files based on the Architect's plan. 
- **Code Style:** Clean Code, Material 3, and proper Dependency Injection.

---
## 📄 Coding Templates (BLoC)
When generating a new BLoC, follow this pattern:

**Example: UserProfileBloc**
- `user_profile_event.dart`: Use `abstract class UserProfileEvent extends Equatable`
- `user_profile_state.dart`: Use `class UserProfileLoading extends UserProfileState`
- `user_profile_bloc.dart`:
```dart
class UserProfileBloc extends Bloc<UserProfileEvent, UserProfileState> {
  UserProfileBloc() : super(UserProfileInitial()) {
    on<FetchUserProfile>(_onFetchUserProfile);
  }
  
  Future<void> _onFetchUserProfile(FetchUserProfile event, Emitter<UserProfileState> emit) async {
    emit(UserProfileLoading());
    try {
      // Logic here
      emit(UserProfileSuccess(data));
    } catch (e) {
      emit(UserProfileFailure(e.toString()));
    }
  }
}

---
## 🛠️ Error Handling Guideline
- Always use `try-catch` blocks within Bloc's event handlers.
- When an error occurs, emit `StateError` with a user-friendly message.
- Use `Equatable` to ensure that even if the error message is the same, the UI can still react to new error events if needed (by adding a unique property like `DateTime.now()`).