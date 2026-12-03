import { Platform } from "react-native";
import { API_BASE_URL } from "./client";
import { getAccessToken } from "../utils/storage";

export type SignalAttachment = {
  id: number;
  signal_id: number;
  uploaded_by: number;
  original_filename: string;
  stored_filename: string;
  file_path: string;
  content_type: string;
  file_size_bytes: number;
  created_at: string;
};

export async function uploadAttachment(signalId: number, imageUri: string) {
  const token = await getAccessToken();

  const formData = new FormData();

  if (Platform.OS === "web") {
    const imageResponse = await fetch(imageUri);
    const blob = await imageResponse.blob();

    const file = new File([blob], "signal-image.jpg", {
      type: blob.type || "image/jpeg",
    });

    formData.append("file", file);
  } else {
    formData.append("file", {
      uri: imageUri,
      name: "signal-image.jpg",
      type: "image/jpeg",
    } as any);
  }

  const response = await fetch(
    `${API_BASE_URL}/signals/${signalId}/attachments`,
    {
      method: "POST",
      headers: {
        Authorization: `Bearer ${token}`,
      },
      body: formData,
    }
  );

  if (!response.ok) {
    const errorData = await response.json();
    throw errorData;
  }

  return response.json();
}

export async function getSignalAttachments(
  signalId: number
): Promise<SignalAttachment[]> {
  const token = await getAccessToken();

  const response = await fetch(
    `${API_BASE_URL}/signals/${signalId}/attachments`,
    {
      headers: {
        Authorization: `Bearer ${token}`,
      },
    }
  );

  if (!response.ok) {
    const errorData = await response.json();
    throw errorData;
  }

  return response.json();
}

export function getAttachmentUrl(filePath: string) {
  const normalizedPath = filePath.replaceAll("\\", "/");
  return `${API_BASE_URL}/${normalizedPath}`;
}