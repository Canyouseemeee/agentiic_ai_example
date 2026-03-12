import 'package:equatable/equatable.dart';

/// Base class สำหรับทุกๆ Event ในโปรเจกต์
abstract class BaseEvent extends Equatable {
  const BaseEvent();

  @override
  List<Object?> get props => [];
}

/// Base class สำหรับทุกๆ State ในโปรเจกต์
abstract class BaseState extends Equatable {
  const BaseState();

  @override
  List<Object?> get props => [];
}

// --- Common States (ตัวเลือกเสริม: เอาไว้ใช้กับหน้าที่มีสถานะพื้นฐานเหมือนกัน) ---

class StateInitial extends BaseState {}

class StateLoading extends BaseState {}

class StateError extends BaseState {
  final String message;
  const StateError(this.message);

  @override
  List<Object?> get props => [message];
}