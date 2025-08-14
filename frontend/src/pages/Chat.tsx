import React from 'react';
import { useAuth } from '../hooks/useAuth';
import Loading from '../components/common/Loading';
import ChatContainer from '../components/chat/ChatContainer';

const Chat: React.FC = () => {
  const { user, loading } = useAuth();

  if (loading) {
    return <Loading text="Loading chat..." />;
  }

  if (!user) {
    return (
      <div className="text-center py-12">
        <h2 className="text-2xl font-bold text-gray-900 mb-4">Please log in to access chat</h2>
        <p className="text-gray-600">You need to be authenticated to use the chat feature.</p>
      </div>
    );
  }

  return (
    <div className="max-w-6xl mx-auto p-4">
      <div className="h-[calc(100vh-200px)]">
        <ChatContainer />
      </div>
    </div>
  );
};

export default Chat; 