import { createNativeStackNavigator } from "@react-navigation/native-stack";
import CreateSignalScreen from "../screens/student/CreateSignalScreen";
import SignalDetailScreen from "../screens/student/SignalDetailScreen";
import StudentHomeScreen from "../screens/student/StudentHomeScreen";

export type StudentStackParamList = {
  StudentHome: undefined;
  CreateSignal: undefined;
  SignalDetail: { signalId: number };
};

const Stack = createNativeStackNavigator<StudentStackParamList>();

export default function StudentNavigator() {
  return (
    <Stack.Navigator>
      <Stack.Screen
        name="StudentHome"
        component={StudentHomeScreen}
        options={{ title: "CampusLensAI" }}
      />
      <Stack.Screen
        name="CreateSignal"
        component={CreateSignalScreen}
        options={{ title: "Create Signal" }}
      />
      <Stack.Screen
        name="SignalDetail"
        component={SignalDetailScreen}
        options={{ title: "Signal Detail" }}
      />
    </Stack.Navigator>
  );
}